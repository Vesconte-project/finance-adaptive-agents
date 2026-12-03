# Host inputs that change a unit without touching its file

Use this when the question is "does this root unit, on this host, still run what was
reviewed?". Comparing the unit file with the repository is not enough. systemd merges other
files, other names and another environment into the unit, and each can change the command, the
identity or the code that loads.

**Evidence scope.** Two independent review rounds (2026-12) of a read-only checker that decides
whether a host's systemd state matches reviewed units. The reviewers built fake host trees and
showed which of the inputs below the checker missed: each missed input left it reporting the
host as clean. systemd's own behaviour is taken from the systemd 255 man pages
(`systemd.unit(5)`, `systemd.exec(5)`, `systemd-system.conf(5)`, `systemd.syntax(7)`,
`systemd.environment-generator(7)`) and from `systemd-analyze unit-paths` on Ubuntu 24.04
(systemd 255.4). No unit was started to prove an effect. Check the installed release's man
pages and `systemctl cat`/`systemctl show` on the target.

## The rule that held

A host file that applies to a reviewed unit must be **byte-identical to the tracked file for
that same unit and path**, and must itself be a safe file: a regular file owned by root, with no
group or other write and one link, in a safe directory. Anything else blocks until reviewed.
This needs a tracked, reviewed baseline. Without one, use the inspection method in `SKILL.md`
and the lists below as the checklist.

The checker's first version listed dangerous keys and variables instead, and review found all
of these passing: `User=root`, a `+`, `!` or `!!` command prefix, `AmbientCapabilities=`,
`NoNewPrivileges=no` with `SupplementaryGroups=docker`, `ExecStart=` reset to another reviewed
script or other arguments, `WorkingDirectory=` (the import root of a `python -m` that lacks `-I`),
`PassEnvironment=`, and tool variables such as rclone's `RCLONE_CONFIG_<REMOTE>_<KEY>`,
`DOCKER_HOST` and `GIT_CONFIG_VALUE_<n>`. Even a drop-in that holds only a comment is
unreviewed. Keep a deny-list only as a second net for reviewed sources. The byte rule covers
files only: the manager environment and the residual inputs at the end need their own reads.
Reading `system.conf` alone is not enough; the final review still blocked on the runtime
channels listed under "Environment the unit does not declare".

Check each drop-in **file**, not only its directory. The checker accepted a `0666` drop-in with
harmless content in a root-owned directory; any local user could later have added
`ExecStartPre=+…` to a root unit through it.

## Drop-in directories that apply to one unit

From `systemd.unit(5)`, for a unit `foo-bar@x.service`:

- `foo-bar@x.service.d/`, then the template's `foo-bar@.service.d/`;
- prefix directories made by cutting the name after each dash: `foo-bar-.service.d/`,
  `foo-.service.d/`. A `<prefix>-.service.d/` applies to every service with that prefix;
- the type directory `service.d/` (`socket.d/`, `timer.d/`, …), which applies to every unit of
  that type, with lower precedence than name-specific directories;
- for an alias, the `.d/`, `.wants/` and `.requires/` of the aliased name and of every alias. For
  templates: the template, template aliases, the instance and all alias instances.

Drop-ins are read from the unit search path, at least `/etc`, `/run` and `/usr/lib`. Do not
rely on a hand-written list: `systemctl show -p FragmentPath -p DropInPaths <unit>` and
`systemctl cat <unit>` show what the manager loaded.

## Files that replace the reviewed unit

- **A literal instance file.** systemd first looks for the literal unit name, then for the
  template. A regular file `foo@x.service` (or a timer `foo@x.timer` with another `Unit=`)
  replaces the reviewed template for that instance only. Accept instance names only when no
  unit file of that name exists; `.d/` and dependency directories are the only legitimate
  per-instance entries.
- **An alias symlink.** A top-level link `alias.service -> foo.service` makes the alias's
  drop-ins apply to `foo.service`. A link to `/dev/null` is a mask and runs nothing.
- **A unit of the same name earlier in the search path.** `systemd-analyze unit-paths` on
  Ubuntu 24.04 (systemd 255.4) lists, earliest first:
  `/etc/systemd/system.control`, `/run/systemd/system.control`, `/run/systemd/transient`,
  `/run/systemd/generator.early`, `/etc/systemd/system`, `/etc/systemd/system.attached`,
  `/run/systemd/system`, `/run/systemd/system.attached`, `/run/systemd/generator`,
  `/usr/local/lib/systemd/system`, `/usr/lib/systemd/system`, `/run/systemd/generator.late`.
  The `.attached` directories are missing from the man page's table but present in this list.
  `$SYSTEMD_UNIT_PATH` in the manager's own environment replaces the search path, or is put
  in front of it when the value ends with `:`.
- **Generated units.** Generators write units at boot and on every reload. An fstab mount over
  a code or binary tree changes what every unit executes there. A read-only check cannot decide
  it; report it as unknown, never as clean.

## Environment the unit does not declare

- **Every unit:** `systemd.exec(5)` lists, besides the unit's own settings, the manager's
  default environment: `DefaultEnvironment=` in `system.conf` and `system.conf.d/` (under
  `/etc`, `/run`, `/usr/local/lib`, `/usr/lib`), the kernel option `systemd.setenv=`, and
  `systemctl set-environment`. System environment generators in
  `/{etc,run,usr/local/lib,usr/lib}/systemd/system-environment-generators/` run at manager start
  and on every reload and can change that block.
  `systemctl show-environment` prints the block in effect; Ubuntu 24.04 ships
  `snapd-env-generator` and a stock block with only `PATH` and `LANG` (observed on one machine).
- **`ManagerEnvironment=`** sets variables for the manager process only. Per
  `systemd-system.conf(5)`, the system manager does not pass them to services, but
  `PassEnvironment=` imports named variables from the manager, and the manager's own variables
  (such as `$SYSTEMD_UNIT_PATH`) change how it loads units. Blocking on it like
  `DefaultEnvironment=` over-approximates, which is acceptable for a blocking check.
- **More sections than `[Service]`.** `Environment=` and `EnvironmentFile=` are valid in
  `[Service]`, `[Socket]`, `[Mount]` and `[Swap]`. A socket's `ExecStartPre=` gets its own
  `EnvironmentFile=`.
- **Spaces around `=`.** `systemd.syntax(7)`: whitespace right before or after `=` is ignored.
  `EnvironmentFile = /srv/x.env` is a valid line that a `^EnvironmentFile=` match misses.
- **Env files nobody inventories.** If the audit reads only the env files it declared, a key
  such as `LD_PRELOAD` in another file the unit loads passes. Read the key names of every file
  each unit loads.

## Keys inside a reviewed unit that change what runs

Even in reviewed text, some keys change what the command resolves to or what it can see:
`RootDirectory=`, `RootImage=`, `MountImages=`, `ExtensionImages=`, `ExtensionDirectories=`,
`BindPaths=`, `BindReadOnlyPaths=` and `ExecSearchPath=` (checked against `systemd.exec(5)`,
systemd 255). Trigger keys start other units: a timer's `Unit=`, a socket's `Service=`, and
`OnFailure=`, `OnSuccess=`, `Wants=`, `Requires=`, `BindsTo=`, `Upholds=`, plus
`[Install] Also=` at enable time. A trigger that names an unreviewed unit runs that unit's
code, often as root; follow each one to a reviewed unit.

## Variables that change what a tool runs

Loader and interpreter variables (`LD_PRELOAD`, `LD_LIBRARY_PATH`, `PATH`, `PYTHONPATH`,
`PYTHONHOME`, `PYTHONSTARTUP`, `BASH_ENV`, …) are the known part. Tool-specific variables
are the part a list misses. Examples the reviews named:

- rclone reads `RCLONE_CONFIG_<REMOTE>_<KEY>` ahead of its config file, so a variable can
  redirect an endpoint or, for an sftp remote, name the ssh command (rclone's documented
  precedence; rclone was not run in the review);
- `DOCKER_HOST` chooses the daemon a `docker` call talks to;
- `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_<n>`/`GIT_CONFIG_VALUE_<n>` inject Git configuration. When
  a unit trusts a repository through `GIT_CONFIG_KEY_<n>=safe.directory`, a check of key names
  alone misses a drop-in that changes the value, and any variable naming the repository, to
  point root Git at another repository.

## python3 in a root unit

- Require `-I`. It drops the script's directory and the current directory from `sys.path` and
  ignores `PYTHON*` variables and the user site.
- Refuse `-c`, `-m`, `-` and a missing script (stdin), because each runs code other than a
  reviewed file. `-m` imports from `sys.path`. A directory or archive passed as the script runs
  its `__main__.py`.
- Refuse `-O`/`-OO`: they strip `assert` statements.
- Refuse the `@` Exec prefix for python3. It sets `argv[0]`, which reviewers expect to steer
  Python's prefix and `pyvenv.cfg` lookup (reasoned, not reproduced).
- `-I` keeps system site-packages, including `/usr/local/lib/python3.X/dist-packages` on
  Debian and Ubuntu, so their `.pth` files still run (verified with `python3 -I` on Ubuntu 24.04,
  Python 3.12).

When allow-listing system commands in `Exec` lines, getopt-style tools accept options anywhere
before `--`. Refuse option-like words wherever they appear, for example `systemctl -H <host>`
or `logger -f <file>`.

## Outside a unit-level audit

These change what every unit loads and are not systemd configuration. State them as residual
risk instead of implying the audit covers them:

- `/etc/ld.so.preload`;
- `.pth` files and modules in system site-packages;
- the integrity of the binaries and libraries themselves.
