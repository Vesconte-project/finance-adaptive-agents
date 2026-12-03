---
name: root-git-in-untrusted-checkouts
description: Use when root or another privileged identity (a root systemd step, a sudo installer, a release or admission gate) runs Git over a checkout, mirror or release tree that another account created or could write, or when `safe.directory` is proposed to silence "dubious ownership" for such a caller. Not for a user's Git over their own checkouts, CI jobs over their own workspace, or Git hosting permissions.
---

# Root Git in checkouts someone else could write

A privileged process needs a commit, a ref or a file from a Git checkout, and Git answers
`fatal: detected dubious ownership`. The quick fix, `safe.directory=<path>`, switches off the
one protection that stops the checkout's owner from running commands as the caller. This Skill
covers the safer design: the privileged identity owns everything Git reads, that is checked
before the first Git call, and Git runs in a closed environment as a second layer.

This Skill grants nothing. Changing how a privileged job reads a checkout, or rebuilding a
host checkout, follows the host's own authorisation and change process.

**Evidence scope.** Independent security reviews in 2026-12 of a change that removed
`safe.directory` from a root tool: two rounds, two independent reviewers each, in throwaway
containers without network, as real root, on Git 2.43.0 (Ubuntu noble package `1:2.43.0-1ubuntu7.3`) and
2.47.3 (Debian trixie). **Not established:** an unpatched upstream 2.43.0 build, other
distributions and versions, and any real target host. Check `git --version` and the
distribution's changelog on the target before relying on version-specific behaviour.

## Rules

1. **`safe.directory` over another account's checkout is a privilege escalation, not a fix.**
   With it, the owner's `.git/config`, and anything it includes, is trusted by the privileged
   process. Reproduced as root: the owner keeps `HEAD` at the expected commit, deletes one
   object, and declares a partial clone whose promisor remote has their own `uploadpack` (or an
   `ext::` URL). Root's `git show <pin>:<file>` then fetches the missing object lazily and runs
   the owner's command. A hash pin on the content does not help: the command runs during the
   read, before any comparison.
2. **Make the privileged identity own what Git reads; do not trust paths.** Build the checkout
   as that identity, and only from a trusted source: a network remote, or a local repository
   that identity already owns and that passes the checks below. Use `--no-hardlinks` for a
   local source; a plain local clone hard-links object files, which keep the source's owner.
   Never clone as root from a local path or `file://` URL that another account owns or can
   write, and never add `safe.directory` to make such a clone work: the clone itself is root Git
   over that account's repository. Then Git's own ownership check stays on and no
   `safe.directory` is needed. Compare the result with the pin before use. To repair a checkout,
   rebuild it. Do not `chown -R` it: a write descriptor someone already holds open survives the
   chown.
3. **Before the first Git call, check every component and every entry under `.git`, files
   included.** Use `lstat` and resolve nothing first: the input path must already be the
   canonical absolute path, and a check that canonicalises it (`realpath`, `resolve()`) checks
   the link target and accepts the link. Every ancestor from `/` must be a real
   directory owned by root (or the operator), with no group or other write. The checkout,
   `.git` and every directory and file under it must be the operator's, real directories or
   regular files, with no group or other write. Refuse symlinks, FIFOs, sockets and devices, a
   `.git` file (`gitdir:`), redirect files and `*.promisor` packs. Bound the walk and refuse
   beyond the bound. A check that covered only directories and `config` let a `0666`
   `packed-refs` move `main` to an unmerged commit, so a "commit is in main" admission
   accepted it.
4. **Run Git in a closed environment as the second layer.** Replace the environment instead of
   inheriting it, and block every transport with an empty `GIT_ALLOW_PROTOCOL`.
   `-c protocol.allow=never` alone is not enough: a repository's own
   `protocol.<name>.allow=always` beats it (2.43.0 and 2.47.3). Do not pin `GIT_DIR`, which
   switches the ownership check off. Use `GIT_CEILING_DIRECTORIES=<parent>` and assert that
   `rev-parse --absolute-git-dir` is `<checkout>/.git` before anything else.
5. **Read with plumbing that runs nothing.** `cat-file blob <commit>:<path>` instead of
   `show`. Use fixed, fully qualified ref names such as `refs/remotes/origin/main`. Exit
   status 1 counts as "no" only for commands where it means that (`--verify --quiet`,
   `merge-base --is-ancestor`); any other failure is "could not verify", with a closed message
   that carries no path, config value or Git output. Adding any other command means re-testing
   it against hostile configuration and widening the deny-list first.
6. **Hash pins protect bytes, not decisions made from refs.** `HEAD == pin` and ancestry
   checks read refs that a writable `HEAD` or `packed-refs` can rewrite. Ownership checks are
   still needed when every file is pinned by digest.
7. **Prove the attack does not run.** Each guard needs a hostile-checkout test that shows the
   attacker's command does **not** run, next to a control that shows it **does** run without
   the guard. Mutation-check the guards.
8. **One fixed caller does not close the class on the host.** Within the access you already
   have, search every privileged path for Git with `safe.directory`: `-c`, config files, and `GIT_CONFIG_KEY_<n>` in unit
   environments. Treat a root job over a mirror that a service account writes as the same
   escalation, even inside a sandboxed unit.

## References

- Attack paths, Git behaviour observed on the two builds, and what was not established:
  [references/attack-paths-and-git-behaviour.md](references/attack-paths-and-git-behaviour.md).
- The ownership walk, the closed invocation, the config deny-list and the test design, with
  examples that the catalog repository's own tests execute:
  [references/checks-invocation-and-tests.md](references/checks-invocation-and-tests.md).

## When not to apply

The checks are strict on purpose. They refuse shallow clones (`shallow` is a redirect file),
checkouts under a home directory or `/tmp` (the ancestor rule), and linked worktrees (`.git`
is a file). Build privileged checkouts where they pass instead of relaxing the rules.

When the process reads only checkouts its own identity created, and no other account can
write them or their ancestors, Git's default ownership check already holds. Keep it on and do
not add `safe.directory`; the closed environment is still cheap defence in depth. Dropping
privilege for the Git step (`runuser` to the checkout's owner) is a different design: it trusts
the result only as much as that owner, so use it only when the decision does not need more.
