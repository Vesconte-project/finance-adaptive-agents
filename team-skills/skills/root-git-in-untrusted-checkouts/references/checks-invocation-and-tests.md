# Checks, closed invocation and tests

These are examples for a Linux host and Git 2.43 or later. The catalog repository's tests
(`tests/test_root_git_checkout_examples.py`) execute them, as a normal user, on the Git installed
where the tests run; a materialized copy of this Skill does not include those tests. Adapt names and bounds to the target, and keep every refusal
closed: no path, configuration value or Git output in the message.

## 1. Ownership walk before any Git process

`operator` is the uid that runs Git: `0` in production. A non-root run can only trust its own
files, so it gains nothing.

```python
import os
import stat

REDIRECTS = (
    "commondir",
    "shallow",
    "info/grafts",
    "objects/info/alternates",
    "objects/info/http-alternates",
)


class Untrusted(Exception):
    """A closed refusal. The message never carries a path or a value."""


def _require(path, owners, directory):
    try:
        status = os.lstat(path)
    except OSError:
        raise Untrusted("unreadable entry") from None
    if directory:
        right_kind = stat.S_ISDIR(status.st_mode)
    else:
        right_kind = stat.S_ISREG(status.st_mode)
    if not right_kind or status.st_uid not in owners or status.st_mode & 0o022:
        raise Untrusted("unsafe entry")


def trusted_checkout(checkout, operator=0, max_entries=100_000, max_depth=64):
    """Raise Untrusted unless nobody but `operator` can change what Git reads."""
    if (
        not checkout.startswith("/")
        or checkout.startswith("//")
        or checkout.count("/") < 2
        or ":" in checkout
        or "\0" in checkout
        or os.path.normpath(checkout) != checkout
    ):
        raise Untrusted("path")
    parts = checkout.split("/")
    for end in range(1, len(parts)):
        _require("/".join(parts[:end]) or "/", {0, operator}, directory=True)
    _require(checkout, {operator}, directory=True)
    git_directory = os.path.join(checkout, ".git")
    _require(git_directory, {operator}, directory=True)

    def unreadable(_error):
        raise Untrusted("unreadable entry")

    entries = 0
    for parent, directories, files in os.walk(git_directory, onerror=unreadable):
        if parent[len(git_directory):].count("/") >= max_depth:
            raise Untrusted("too deep")
        entries += len(directories) + len(files)
        if entries > max_entries:
            raise Untrusted("too many entries")
        for name in directories:
            _require(os.path.join(parent, name), {operator}, directory=True)
        for name in files:
            _require(os.path.join(parent, name), {operator}, directory=False)
            if name.endswith(".promisor"):
                raise Untrusted("promisor pack")
    for name in REDIRECTS:
        if os.path.lexists(os.path.join(git_directory, name)):
            raise Untrusted("redirect")
```

Why each part is there:

- **Nothing is resolved first.** `lstat` on every component catches a symlinked checkout,
  parent, `.git` or ref. Calling `resolve()` first would check the target and accept the link.
- **Files as well as directories.** `os.walk` lists a symlink to a directory under
  `directories` without entering it; `lstat` then refuses it. FIFOs, sockets, devices and
  symlinks to files fail the regular-file test. A hard link is judged by its inode's owner, so
  an object file hard-linked from another user's clone is refused. A second link to a root-owned
  file is harmless: nobody else can write that inode.
- **`onerror` must raise.** The default `os.walk` skips directories it cannot list, which would
  turn an unreadable subtree into a pass.
- **Bounds.** A long-lived checkout that accumulates loose objects can exceed the entry bound.
  Rebuild it; do not raise the bound by hand.
- **Ancestors** may also belong to root. In production the operator is root, so the sets are
  the same.

## 2. Closed Git invocation

Run this only after the walk accepted `$CHECKOUT`, the absolute path exactly as checked.

```bash
closed_git() {
  case $CHECKOUT in /?*) ;; *) return 2 ;; esac
  case $CHECKOUT in *:*) return 2 ;; esac
  [ -n "${CHECKOUT%/*}" ] || return 2
  (cd / && exec env -i PATH=/usr/bin:/bin HOME=/nonexistent LC_ALL=C \
    GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null \
    GIT_ALLOW_PROTOCOL= GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 \
    GIT_CEILING_DIRECTORIES="${CHECKOUT%/*}" \
    timeout 30 git -C "$CHECKOUT" \
      -c core.fsmonitor=false -c core.hooksPath=/dev/null -c core.commitGraph=false \
      "$@" </dev/null)
}

# First call, always: Git must be reading the checked directory and no other.
git_directory=$(closed_git rev-parse --absolute-git-dir) &&
  [ "$git_directory" = "$CHECKOUT/.git" ] || exit 1
```

- `PATH=/usr/bin:/bin` assumes the distribution's Git. If the target's Git lives elsewhere,
  put that directory there instead, and check the binary and its ancestors the same way.
- `env -i` drops every inherited `GIT_*` (including `GIT_DIR`, `GIT_CONFIG_COUNT` and
  `GIT_ALLOW_PROTOCOL`), `SUDO_UID`, `HOME`, `XDG_CONFIG_HOME` and `LD_*`. `PATH` is fixed, so a
  hostile `git` earlier in the caller's `PATH` is not found.
- `GIT_ALLOW_PROTOCOL=` (set and empty) blocks every transport whatever the repository
  configures. `GIT_NO_LAZY_FETCH=1` is an extra for builds that honour it.
- `GIT_CEILING_DIRECTORIES` is the checkout's parent. It never excludes the starting directory.
- `core.commitGraph=false` keeps a commit-graph file from deciding the ancestry that
  `merge-base --is-ancestor` reports. That was the reviewed implementation's own reasoning; a mutation
  test showed the setting is exercised, but no attack through the commit graph was reproduced.
- Read bytes with `closed_git cat-file blob "$PIN:$FILE"`, check ancestry with
  `closed_git merge-base --is-ancestor "$PIN" refs/remotes/origin/main`, and treat exit status
  1 as "no" only for that and for `rev-parse --verify --quiet`.

## 3. Configuration deny-list

After the Git-directory assertion, list the repository's own keys and refuse the ones that load
another file, start a fetch or run a program. This is a first layer; the closed environment
must still block what it misses.

```python
import re

DENIED = re.compile(
    r"(include|includeif)\..*"
    r"|core\.(fsmonitor|sshcommand|gitproxy)"
    r"|extensions\.partialclone"
    r"|remote\..*\.(uploadpack|receivepack|vcs|promisor|partialclonefilter)"
)


def denied_keys(listing: bytes) -> int:
    """Count refused keys in `config --no-includes --show-scope --name-only -z --list`."""
    fields = listing.split(b"\0")
    if fields[-1:] != [b""] or len(fields) % 2 != 1:
        raise ValueError("unparseable listing")
    pairs = zip(fields[0:-1:2], fields[1:-1:2])
    return sum(
        1
        for scope, name in pairs
        if scope != b"command" and DENIED.fullmatch(name.decode("utf-8", "replace").lower())
    )
```

Get the listing with `closed_git config --no-includes --show-scope --name-only -z --list`.
`--no-includes` lists `include.path` itself instead of following it, so the include is refused.
Git prints section and key names in lower case and keeps the subsection's case; `.*` covers
the subsection. Keys from `config.worktree` appear under the `worktree` scope and are checked
too. The `command` scope is the caller's own `-c` values. Refusing `extensions.worktreeConfig`
as well is a cheap option if release checkouts never need it.

## 4. Tests that prove the guard

- **Hostile checkout with a marker.** Each attack writes a marker file when its command runs.
  Assert the marker is absent under the guard, and in the same test that it **is** present
  with plain Git. Without the control, a test that "passes" may only show that the attack
  setup is broken.
- **Refused before any Git process.** Patch the subprocess call with a spy and assert it was
  never called for each refused shape: other owner, group or other write, symlink at each
  level, FIFO, `gitdir:` file, each redirect file, a promisor pack, the entry and depth bounds.
- **Each reproduced case:** `packed-refs` at `0666` moving `main`, with a control at `0644`
  where the same rewrite really changes the admission result; another user's
  `config.worktree`; a symlinked ref; a loose object of another owner.
- **Each switch on its own.** A dynamic test with only `GIT_ALLOW_PROTOCOL=""` (no lazy-fetch
  variable) and a control without both. In the reviewed implementation, removing `GIT_ALLOW_PROTOCOL`
  was caught only by a static assertion until such a test was added.
- **Real root once.** Ownership cannot be faked faithfully as a normal user. Run one test as
  root in a throwaway container without network: a root `--no-hardlinks` clone of a
  root-owned source is accepted, a plain hard-linking clone of a user checkout (made possible
  only by a `safe.directory` leftover, which is exactly what not to do) is refused, and Git
  itself reports dubious ownership for a user-owned checkout with the guard bypassed.
- **Independent of the runner's umask and `TMPDIR`.** Under `umask 002`, `git init` makes
  group-writable directories and most accepted-path tests fail. Under a `TMPDIR` such as `/tmp`
  (mode 1777) the ancestor rule refuses everything. Build fixtures in a private `0700`
  directory with umask 022. For an unsafe real ancestor outside the fixture, patch `lstat` for
  that exact path only. A `noexec` temporary mount makes the hostile scripts fail, so the
  controls fail too.
- **Mutation-check every guard:** remove the file loop, the directory loop, the regular-file
  test, the mode mask, the ceiling, the Git-directory assertion, `GIT_ALLOW_PROTOCOL`, the
  deny-list and the bounds one at a time. Each must fail a test.
