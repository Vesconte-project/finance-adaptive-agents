# Attack paths and Git behaviour

Everything marked *reproduced* was run as real root in throwaway containers without network,
on Git 2.43.0 (Ubuntu noble `1:2.43.0-1ubuntu7.3`) and 2.47.3, by at least one of two
independent reviewers in 2026-12. *Observed* means seen in one review and not repeated.
Everything else is labelled with its source.

## Commands from repository configuration

With `safe.directory` set for another account's checkout, that account's configuration runs
with the caller's privileges.

**Lazy fetch from a partial clone (reproduced).** The owner keeps `HEAD` at the expected
commit, deletes one object, and sets `extensions.partialClone` and a promisor remote. Any read
that needs the missing object, such as `cat-file`, `show` or `merge-base` over a missing
commit, starts a fetch. Five transports ran the owner's command under plain Git:

- `file://` with a hostile `remote.<name>.uploadpack`;
- `ext::` with `protocol.ext.allow=always`;
- `ext::` with `protocol.allow=always`;
- ssh with `core.sshCommand`;
- `git://` with `core.gitProxy`.

`remote.<name>.promisor=true` alone, without `extensions.partialClone`, was enough on both
builds (observed).

**Other keys that can run commands:** `core.fsmonitor` (ran under `status` in a control test),
hooks and `core.hooksPath` (ran in a control test), and `include.path`/`includeIf.*`, which can
pull any of these from another file. `remote.<name>.receivepack` and `remote.<name>.vcs` name
programs for push and remote helpers; the reviewed implementation refused them without exercising them.

**Read commands that ran nothing (observed).** In a root-owned repository whose config
included a hostile file setting `core.fsmonitor`, `core.sshCommand`, `core.gitProxy`,
`core.pager`, `core.hooksPath`, `pager.*`, an alias, `credential.helper`, `gc.auto`,
`maintenance.auto`, `trace2.eventTarget`, `diff.external`, `gpg.program`,
`filter.<name>.process`, `uploadpack.packObjectsHook` and a promisor remote, these ran no command
even with a plain environment, apart from the lazy fetch:

- `rev-parse --absolute-git-dir`, `rev-parse --verify --quiet <ref>`;
- `config --list`;
- `merge-base --is-ancestor`;
- `cat-file blob <commit>:<path>`, which applies no textconv or filter.

Other commands, and other Git versions, were not covered. Keep privileged reads to this set and
re-test before adding one.

## Which switches block the fetch

Partial clone with a missing blob and a missing parent commit, all five transports, identical
on both builds:

| Invocation | Owner's command ran |
| --- | --- |
| plain Git | yes |
| `-c protocol.allow=never` only | **yes**, when the repository sets `protocol.<name>.allow=always` |
| `GIT_ALLOW_PROTOCOL=""` only | no |
| `GIT_NO_LAZY_FETCH=1` only | no |
| both | no |

- The per-protocol setting is more specific than `protocol.allow`, so a command-line general
  value does not override a repository's per-protocol value.
- `git(1)` documents `GIT_ALLOW_PROTOCOL` as overriding any existing configuration. An empty
  list allows nothing.
- `GIT_NO_LAZY_FETCH` is documented upstream from Git 2.44. It is absent from the Ubuntu 2.43.0
  man page, yet that build honoured it, presumably through a distribution backport. An
  unpatched upstream 2.43.0 was not tested. Keep it as an extra, never as the only block.

## How the ownership check is lost

- **An explicit `GIT_DIR` turns it off (reproduced).** As root, `git -C <user repo> rev-parse
  HEAD` fails with "dubious ownership"; the same command with `GIT_DIR=<user repo>/.git`
  succeeds. Pinning `GIT_DIR` to "make discovery deterministic" therefore reopens the hole.
- **`SUDO_UID`.** Per `git-config(1)` (`safe.directory`), Git running as root under sudo also
  accepts repositories owned by the uid in `SUDO_UID`. Remove it from the environment.
- **Leftover `safe.directory=*`** in `/etc/gitconfig` or root's global config was ignored once
  the system and global config were closed (`GIT_CONFIG_NOSYSTEM=1`,
  `GIT_CONFIG_GLOBAL=/dev/null`) (observed). Without that, it applies to every repository.

## Git answering from the wrong repository

- **Enclosing repository (reproduced).** If `<checkout>/.git` exists but is not a valid Git
  directory, discovery continues upward and Git answers from an enclosing repository, such as
  a parent checkout that holds other checkouts below it.
  `GIT_CEILING_DIRECTORIES=<checkout's parent>` stops the walk. It does not exclude the starting
  directory, so the checkout itself is still found.
- **A `:` in the path splits `GIT_CEILING_DIRECTORIES`** (reproduced), because the variable is a
  colon-separated list. Refuse such paths.
- **A bare-looking checkout root** reports `<checkout>`, not `<checkout>/.git`, as its Git
  directory. Asserting `rev-parse --absolute-git-dir` == `<checkout>/.git` refuses it before its
  unchecked `config` is listed.
- **A config deny-list can pass vacuously.** When Git considers the repository dubious or
  absent, `git config --list` still exits 0 and lists only command-line keys (observed). Run the
  Git-directory assertion first and require it to succeed.

## Attacks that remain once configuration is safe

All of these were reproduced against a check that covered directories under `.git` and
`.git/config`, but not other files:

- `packed-refs` at `0666` (or owned by another user) rewritten so `refs/remotes/origin/main`
  names an unmerged commit: the "commit is in main" admission went from refused to accepted.
- A writable `HEAD` can satisfy `HEAD == pin`.
- `config.worktree` owned by another user (with `extensions.worktreeConfig=true` in the root
  config): after the config check passed, it added `include.path` and brought `core.fsmonitor`
  and a promisor back at worktree scope. Only the closed environment stopped the command.
- **Hard-linking local clone.** Root ran a plain `git clone <user path>` (accepted because
  root's global config had `safe.directory=*`). Six object files stayed owned by the user. The
  user rewrote one in place, and root's `cat-file blob` returned the new bytes: Git does not
  verify an object's hash when reading it. Only the later SHA-256 comparison caught it. The
  clone was the mistake twice: root cloned from a path another account controls, and it needed
  `safe.directory` to do so.
- A symlinked ref, or a loose object owned by another user, is accepted unless each file is
  checked.
- `refs/replace` can substitute objects unless `GIT_NO_REPLACE_OBJECTS=1` is set (tested in the
  source change).

Once every directory from `/` down through `.git/**` belongs to the operator without group or
other write, only the operator (root, or a process with `CAP_DAC_OVERRIDE`/`CAP_FOWNER`) can
create, rename or replace entries. Six write and rename attempts by another user after
acceptance all failed (reproduced). Pre-existing files of another owner are the gap that the
file-level check closes.

## Residual inputs a Git-only check does not cover

- **Working-tree files read directly** by the privileged process, outside Git, are another
  input. Either walk them with the same rules or read the
  bytes from the blob that was already verified. In the reviewed implementation they stayed unwalked:
  their bytes were digest-pinned and re-hashed before use.
- **Group bits and ACLs.** A POSIX ACL that grants a named user write shows in the group bits
  through the ACL mask, so a `mode & 0o022` check refuses it (observed once; consistent with the
  ACL rules).
- **Other privileged Git callers on the same host.** The pattern to look for: a root step,
  often a `+` or `!` command in an otherwise sandboxed unit, that runs Git with
  `safe.directory` over a mirror or checkout a service account writes, with no protocol block.
  That is the same lazy-fetch path from the service account to root. The reviews found such a
  caller by reading code, outside the change under review; fixing one caller does not close the
  class.

## Sources

Local man pages of the installed Git 2.43.0, read 2026-12-03: `git(1)` (`GIT_ALLOW_PROTOCOL`,
`GIT_CEILING_DIRECTORIES`, `GIT_CONFIG_NOSYSTEM`) and `git-config(1)` (`safe.directory`,
`protocol.allow`). Upstream documentation for `GIT_NO_LAZY_FETCH` (Git 2.44 and later). The
reproductions are the reviewers' own scripts; they are not part of this package.
