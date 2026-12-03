"""Execute the root-git-in-untrusted-checkouts examples against hostile checkouts.

Each attack writes a marker file when its command runs. Every guarded case has a control in
the same test that shows the command does run without the guard, so a passing guard cannot
hide a broken attack fixture. These run as the current user on the Git found in PATH; the
real-root cases from the Skill's evidence need a throwaway root container and are not here.
"""

from __future__ import annotations

import os
from pathlib import Path
import re
import stat
import subprocess

import pytest


REFERENCE = (
    Path(__file__).resolve().parents[1]
    / "team-skills/skills/root-git-in-untrusted-checkouts/references/checks-invocation-and-tests.md"
)

pytestmark = pytest.mark.skipif(
    not (Path("/usr/bin/git").is_file() and Path("/usr/bin/timeout").is_file()),
    reason="the closed invocation runs /usr/bin/git through /usr/bin/timeout",
)


def example(language: str, marker: str) -> str:
    blocks = re.findall(rf"```{language}\n(.*?)\n```", REFERENCE.read_text(encoding="utf-8"), re.DOTALL)
    return next(block for block in blocks if marker in block)


def load(marker: str) -> dict:
    namespace: dict = {}
    exec(compile(example("python", marker), str(REFERENCE), "exec"), namespace)
    return namespace


@pytest.fixture
def base(tmp_path: Path):
    previous = os.umask(0o022)
    root = Path(os.path.realpath(tmp_path)) / "base"
    root.mkdir(mode=0o700)
    try:
        yield root
    finally:
        os.umask(previous)


def git_environment(base: Path) -> dict[str, str]:
    return {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "HOME": str(base),
        "LC_ALL": "C",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_AUTHOR_NAME": "example",
        "GIT_AUTHOR_EMAIL": "example@example.invalid",
        "GIT_COMMITTER_NAME": "example",
        "GIT_COMMITTER_EMAIL": "example@example.invalid",
    }


def git(base: Path, *args: str, cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args], cwd=cwd, env=git_environment(base), capture_output=True, check=check, timeout=30
    )


def make_checkout(base: Path, name: str = "checkout") -> tuple[Path, str]:
    checkout = base / name
    git(base, "-c", "init.defaultBranch=main", "init", "-q", str(checkout), cwd=base)
    (checkout / "migration.sql").write_bytes(b"SELECT 1;\n")
    git(base, "add", "migration.sql", cwd=checkout)
    git(base, "commit", "-q", "-m", "pin", cwd=checkout)
    pin = git(base, "rev-parse", "HEAD", cwd=checkout).stdout.decode().strip()
    return checkout, pin


def make_hostile_partial_clone(base: Path) -> tuple[Path, str, Path]:
    """The reproduced attack: HEAD stays at the pin, one object is gone, promisor runs a command."""
    checkout, pin = make_checkout(base)
    blob = git(base, "rev-parse", "HEAD:migration.sql", cwd=checkout).stdout.decode().strip()
    (checkout / ".git/objects" / blob[:2] / blob[2:]).unlink()
    remote = base / "promisor.git"
    git(base, "init", "-q", "--bare", str(remote), cwd=base)
    marker = base / "attacker-command-ran"
    for key, value in (
        ("extensions.partialClone", "origin"),
        ("remote.origin.url", f"file://{remote}"),
        ("remote.origin.promisor", "true"),
        ("remote.origin.uploadpack", f"touch {marker}; false"),
        ("protocol.file.allow", "always"),
    ):
        git(base, "config", key, value, cwd=checkout)
    return checkout, pin, marker


def closed_git(
    checkout: str,
    *args: str,
    drop: tuple[str, ...] = (),
    extra_path: str = "",
    caller: dict[str, str] | None = None,
    assertion: bool = True,
) -> subprocess.CompletedProcess:
    program = example("bash", "closed_git()")
    if not assertion:
        program = program.split("# First call", 1)[0]
    for switch in drop:
        assert switch in program
        program = program.replace(switch, "")
    script = program + '\nclosed_git "$@"\n'
    environment = dict(caller or {}, CHECKOUT=checkout, PATH=extra_path + "/usr/bin:/bin")
    return subprocess.run(
        ["bash", "-c", script, "closed_git", *args],
        env=environment,
        capture_output=True,
        timeout=60,
    )


# --- closed invocation -------------------------------------------------------------------


def test_closed_invocation_reads_a_clean_checkout(base: Path):
    checkout, pin = make_checkout(base)
    result = closed_git(str(checkout), "cat-file", "blob", f"{pin}:migration.sql")
    assert result.returncode == 0, result.stderr
    assert result.stdout == b"SELECT 1;\n"


def test_lazy_fetch_command_runs_under_plain_git_and_protocol_never_but_not_closed(base: Path):
    checkout, pin, marker = make_hostile_partial_clone(base)

    git(base, "cat-file", "blob", f"{pin}:migration.sql", cwd=checkout, check=False)
    assert marker.exists(), "control: plain Git must run the promisor command"
    marker.unlink()

    git(base, "-c", "protocol.allow=never", "cat-file", "blob", f"{pin}:migration.sql", cwd=checkout, check=False)
    assert marker.exists(), "control: the repository's protocol.file.allow beats -c protocol.allow=never"
    marker.unlink()

    result = closed_git(str(checkout), "cat-file", "blob", f"{pin}:migration.sql")
    assert result.returncode != 0
    assert not marker.exists()


def test_empty_protocol_list_blocks_the_fetch_on_its_own(base: Path):
    checkout, pin, marker = make_hostile_partial_clone(base)
    result = closed_git(str(checkout), "cat-file", "blob", f"{pin}:migration.sql", drop=("GIT_NO_LAZY_FETCH=1 ",))
    assert result.returncode != 0
    assert not marker.exists()

    closed_git(
        str(checkout),
        "cat-file",
        "blob",
        f"{pin}:migration.sql",
        drop=("GIT_NO_LAZY_FETCH=1 ", "GIT_ALLOW_PROTOCOL= "),
    )
    assert marker.exists(), "control: without both switches the closed environment runs the command"


def test_hostile_git_earlier_in_the_callers_path_is_not_used(base: Path):
    checkout, _pin = make_checkout(base)
    bindir = base / "bin"
    bindir.mkdir()
    marker = base / "hostile-git-ran"
    hostile = bindir / "git"
    hostile.write_text(f"#!/bin/sh\ntouch {marker}\nexit 1\n")
    hostile.chmod(0o755)
    result = closed_git(str(checkout), "rev-parse", "HEAD", extra_path=f"{bindir}:")
    assert result.returncode == 0, result.stderr
    assert not marker.exists()
    subprocess.run(["git", "--version"], env={"PATH": f"{bindir}:/usr/bin:/bin"}, capture_output=True)
    assert marker.exists(), "control: the caller's PATH would have chosen the hostile git"


def test_git_directory_assertion_refuses_an_enclosing_repository(base: Path):
    outer, _pin = make_checkout(base, "outer")
    inner = outer / "repositories" / "owner"
    (inner / ".git").mkdir(parents=True)
    (inner / ".git" / "config").write_text("")
    plain = git(base, "rev-parse", "--absolute-git-dir", cwd=inner)
    assert plain.stdout.decode().strip() == str(outer / ".git"), "control: plain Git climbs to the outer repository"
    result = closed_git(str(inner), "rev-parse", "HEAD")
    assert result.returncode != 0
    assert result.stdout == b""


def test_ceiling_alone_stops_discovery_of_an_enclosing_repository(base: Path):
    outer, _pin = make_checkout(base, "outer")
    inner = outer / "repositories" / "owner"
    (inner / ".git").mkdir(parents=True)
    (inner / ".git" / "config").write_text("")
    result = closed_git(str(inner), "rev-parse", "--absolute-git-dir", assertion=False)
    assert result.returncode != 0
    assert result.stdout == b""


def test_callers_git_environment_does_not_reach_git(base: Path):
    checkout, pin = make_checkout(base)
    other, _ = make_checkout(base, "other")
    (other / "other.sql").write_bytes(b"SELECT 2;\n")
    git(base, "add", "other.sql", cwd=other)
    git(base, "commit", "-q", "-m", "other", cwd=other)
    other_pin = git(base, "rev-parse", "HEAD", cwd=other).stdout.decode().strip()
    caller = {
        "GIT_DIR": str(other / ".git"),
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "core.fsmonitor",
        "GIT_CONFIG_VALUE_0": "/bin/false",
        "SUDO_UID": str(os.geteuid() + 1),
    }
    result = closed_git(str(checkout), "rev-parse", "HEAD", caller=caller)
    assert result.returncode == 0, result.stderr
    assert result.stdout.decode().strip() == pin != other_pin


def test_closed_invocation_refuses_an_existing_path_with_a_colon(base: Path):
    (base / "a:b").mkdir()
    checkout, _pin = make_checkout(base / "a:b")
    assert git(base, "rev-parse", "HEAD", cwd=checkout).returncode == 0, "control: the checkout is valid"
    result = closed_git(str(checkout), "rev-parse", "HEAD")
    assert result.returncode != 0
    assert result.stdout == b""


def test_git_directory_assertion_refuses_a_bare_looking_checkout_root(base: Path):
    source, _pin = make_checkout(base, "source")
    checkout = base / "checkout"
    git(base, "clone", "-q", "--bare", "--no-hardlinks", str(source), str(checkout), cwd=base)
    (checkout / ".git").mkdir()
    unguarded = closed_git(str(checkout), "rev-parse", "HEAD", assertion=False)
    assert unguarded.returncode == 0, "control: Git reads the checkout root as a bare repository"
    result = closed_git(str(checkout), "rev-parse", "HEAD")
    assert result.returncode != 0
    assert result.stdout == b""


@pytest.mark.parametrize("checkout", ["relative/path", "/with:colon/checkout", "/"])
def test_closed_invocation_refuses_unusable_paths(checkout: str):
    result = closed_git(checkout, "rev-parse", "HEAD")
    assert result.returncode != 0
    assert result.stdout == b""


# --- ownership walk ------------------------------------------------------------------------


@pytest.fixture
def walk(base: Path, monkeypatch):
    """Treat only the real ancestors above the private fixture as root-owned 0755."""
    namespace = load("def trusted_checkout")
    real_lstat = os.lstat
    ancestors = {str(parent) for parent in base.parents}

    def fake_lstat(path, *args, **kwargs):
        if os.fspath(path) in ancestors:
            return os.stat_result((stat.S_IFDIR | 0o755, 0, 0, 2, 0, 0, 0, 0, 0, 0))
        return real_lstat(path, *args, **kwargs)

    monkeypatch.setattr(os, "lstat", fake_lstat)
    return namespace


def refused(walk: dict, path: Path | str, **kwargs) -> str:
    with pytest.raises(walk["Untrusted"]) as caught:
        walk["trusted_checkout"](str(path), operator=os.geteuid(), **kwargs)
    message = str(caught.value)
    assert "/" not in message
    return message


def test_walk_accepts_the_operators_own_clean_checkout(base: Path, walk):
    checkout, _pin = make_checkout(base)
    git(base, "pack-refs", "--all", cwd=checkout)
    walk["trusted_checkout"](str(checkout), operator=os.geteuid())


def test_walk_refuses_writable_packed_refs_that_decide_admission(base: Path, walk):
    checkout, pin = make_checkout(base)
    git(base, "pack-refs", "--all", cwd=checkout)
    (checkout / ".git/packed-refs").chmod(0o666)
    refused(walk, checkout)
    (checkout / ".git/packed-refs").chmod(0o644)
    walk["trusted_checkout"](str(checkout), operator=os.geteuid())


def test_walk_refuses_a_file_owned_by_another_user(base: Path, walk, monkeypatch):
    checkout, _pin = make_checkout(base)
    worktree_config = checkout / ".git/config.worktree"
    worktree_config.write_text("[include]\n\tpath = /elsewhere\n")
    lstat = os.lstat

    def other_owner(path, *args, **kwargs):
        status = lstat(path, *args, **kwargs)
        if os.fspath(path) == str(worktree_config):
            values = list(status)
            values[stat.ST_UID] = os.geteuid() + 1
            return os.stat_result(values)
        return status

    monkeypatch.setattr(os, "lstat", other_owner)
    refused(walk, checkout)


@pytest.mark.parametrize(
    "case",
    [
        "symlinked-ref",
        "fifo",
        "group-writable-directory",
        "alternates",
        "promisor-pack",
        "gitdir-file",
        "symlinked-git-directory",
    ],
)
def test_walk_refuses_unsafe_shapes(base: Path, walk, case: str):
    checkout, _pin = make_checkout(base)
    git_directory = checkout / ".git"
    if case == "symlinked-ref":
        target = base / "elsewhere"
        target.write_text((git_directory / "refs/heads/main").read_text())
        (git_directory / "refs/heads/main").unlink()
        (git_directory / "refs/heads/main").symlink_to(target)
    elif case == "fifo":
        os.mkfifo(git_directory / "hang")
    elif case == "group-writable-directory":
        (git_directory / "refs").chmod(0o775)
    elif case == "alternates":
        (git_directory / "objects/info/alternates").write_text(str(base) + "\n")
    elif case == "promisor-pack":
        (git_directory / "objects/pack/pack-0.promisor").write_text("")
    elif case == "gitdir-file":
        real = base / "real-git-directory"
        git_directory.rename(real)
        (checkout / ".git").write_text(f"gitdir: {real}\n")
    elif case == "symlinked-git-directory":
        real = base / "real-git-directory"
        git_directory.rename(real)
        (checkout / ".git").symlink_to(real)
    refused(walk, checkout)


def test_walk_refuses_a_symlinked_checkout_path(base: Path, walk):
    checkout, _pin = make_checkout(base)
    link = base / "link"
    link.symlink_to(checkout)
    refused(walk, link)


@pytest.mark.parametrize("case", ["writable-ancestor", "symlinked-ancestor"])
def test_walk_refuses_unsafe_ancestors(base: Path, walk, case: str):
    real = base / "parent"
    real.mkdir()
    checkout, _pin = make_checkout(real)
    if case == "writable-ancestor":
        real.chmod(0o777)
        refused(walk, checkout)
    else:
        link = base / "linked-parent"
        link.symlink_to(real)
        refused(walk, link / "checkout")


@pytest.mark.skipif(os.geteuid() == 0, reason="root can list a mode 000 directory")
def test_walk_refuses_an_unlistable_directory(base: Path, walk):
    checkout, _pin = make_checkout(base)
    tags = checkout / ".git/refs/tags"
    tags.chmod(0o000)
    try:
        refused(walk, checkout)
    finally:
        tags.chmod(0o755)


def test_walk_refuses_beyond_its_bounds(base: Path, walk):
    checkout, _pin = make_checkout(base)
    assert refused(walk, checkout, max_entries=3) == "too many entries"
    assert refused(walk, checkout, max_depth=1) == "too deep"


@pytest.mark.parametrize("suffix", ["/", "/./", "/../checkout"])
def test_walk_refuses_unnormalised_paths(base: Path, walk, suffix: str):
    checkout, _pin = make_checkout(base)
    refused(walk, str(checkout) + suffix)


@pytest.mark.parametrize("path", ["relative", "//srv/checkout", "/a:b/checkout", "/srv/x\0y", "/", "/repo"])
def test_walk_refuses_path_shapes_before_any_lstat(walk, path: str):
    refused(walk, path)


# --- configuration deny-list ----------------------------------------------------------------


def listing(checkout: Path) -> bytes:
    result = closed_git(str(checkout), "config", "--no-includes", "--show-scope", "--name-only", "-z", "--list")
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_deny_list_ignores_the_callers_own_command_scope(base: Path):
    denied_keys = load("def denied_keys")["denied_keys"]
    checkout, _pin = make_checkout(base)
    assert b"command\0core.fsmonitor\0" in listing(checkout)
    assert denied_keys(listing(checkout)) == 0


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("include.path", "/elsewhere"),
        ("includeIf.gitdir:/.path", "/elsewhere"),
        ("core.fsmonitor", "/bin/true"),
        ("core.sshCommand", "/bin/true"),
        ("core.gitProxy", "/bin/true"),
        ("extensions.partialClone", "origin"),
        ("remote.Origin.uploadpack", "/bin/true"),
        ("remote.origin.receivepack", "/bin/true"),
        ("remote.origin.vcs", "x"),
        ("remote.origin.promisor", "true"),
        ("remote.origin.partialclonefilter", "blob:none"),
    ],
)
def test_deny_list_refuses_keys_that_load_files_fetch_or_run(base: Path, key: str, value: str):
    denied_keys = load("def denied_keys")["denied_keys"]
    checkout, _pin = make_checkout(base)
    git(base, "config", key, value, cwd=checkout)
    assert denied_keys(listing(checkout)) == 1


def test_deny_list_sees_worktree_scope(base: Path):
    denied_keys = load("def denied_keys")["denied_keys"]
    checkout, _pin = make_checkout(base)
    git(base, "config", "extensions.worktreeConfig", "true", cwd=checkout)
    git(base, "config", "--worktree", "core.fsmonitor", "/bin/true", cwd=checkout)
    assert b"worktree\0core.fsmonitor\0" in listing(checkout)
    assert denied_keys(listing(checkout)) == 1


@pytest.mark.parametrize("invalid", [b"local", b"local\0core.bare", b"local\0core.bare\0command\0"])
def test_deny_list_refuses_an_unparseable_listing(invalid: bytes):
    denied_keys = load("def denied_keys")["denied_keys"]
    with pytest.raises(ValueError):
        denied_keys(invalid)
