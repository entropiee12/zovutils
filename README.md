<p align="center">
  <a href="https://zov-lang.pages.dev/about/brand/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://zov-lang.pages.dev/assets/zovi/white-transparent/zovi-white-transparent-64.png">
      <img src="https://zov-lang.pages.dev/assets/zovi/black-transparent/zovi-black-transparent-64.png" alt="Zovi, the Zov mascot" width="48" />
    </picture>
  </a>
</p>

# zovutils

[![Parity CI](https://github.com/entropiee12/zovutils/actions/workflows/parity.yml/badge.svg?branch=master)](https://github.com/entropiee12/zovutils/actions/workflows/parity.yml)
![Version 0.12.0](https://img.shields.io/badge/version-0.12.0-blue)
![Alpha](https://img.shields.io/badge/status-alpha-orange)
![GNU Coreutils target 9.12](https://img.shields.io/badge/target-GNU%20Coreutils%209.12-lightgrey)
![Zov 0.12.0](https://img.shields.io/badge/language-Zov%200.12.0-6f42c1)

`zovutils` is a multicall command-line utilities project written in Zov. It
targets GNU Coreutils 9.12 behavior and compiles through Zov to C99, then to a
native executable with libtcc. Native Windows support is baselined against
Microsoft's official Windows coreutils distribution ([`microsoft/coreutils`](https://github.com/microsoft/coreutils)).

GNU Coreutils is used only as an executable parity-test oracle. No GNU source
is copied, ported, or linked into this project.

## Status

The project is in alpha (`0.12.0`). The current command set is:

- `b2sum`
- `base32`
- `base64`
- `basenc`
- `basename`
- `cat`
- `cksum`
- `chgrp`
- `chcon`
- `chroot`
- `chmod`
- `chown`
- `comm`
- `cp`
- `csplit`
- `cut`
- `date`
- `dd`
- `df`
- `dir`
- `dircolors`
- `dirname`
- `du`
- `echo`
- `env`
- `expand`
- `expr`
- `factor`
- `false`
- `fold`
- `fmt`
- `groups`
- `head`
- `hostid`
- `id`
- `install`
- `join`
- `link`
- `ln`
- `logname`
- `ls`
- `md5sum`
- `mkdir`
- `mkfifo`
- `mknod`
- `mktemp`
- `mv`
- `nice`
- `nohup`
- `nl`
- `nproc`
- `numfmt`
- `od`
- `paste`
- `pathchk`
- `pinky`
- `printenv`
- `pr`
- `printf`
- `ptx`
- `pwd`
- `readlink`
- `realpath`
- `rm`
- `rmdir`
- `runcon`
- `sha1sum`
- `sha224sum`
- `sha256sum`
- `sha384sum`
- `sha512sum`
- `seq`
- `shred`
- `shuf`
- `sleep`
- `stty`
- `sort`
- `stat`
- `stdbuf`
- `sum`
- `sync`
- `split`
- `tac`
- `tail`
- `tee`
- `test` / `[`
- `timeout`
- `touch`
- `tsort`
- `truncate`
- `tr`
- `unexpand`
- `true`
- `tty`
- `unlink`
- `uname`
- `vdir`
- `users`
- `uniq`
- `wc`
- `who`
- `whoami`
- `yes`

Each command is available through `zovutils <command>` and, after installation,
through a command-name symlink. Compatibility work is ongoing; passing the
current test suite is not a claim of complete GNU Coreutils compatibility.

The parity workflow is configured for Linux and macOS on `x86_64` and
`aarch64`. See the [compatibility policy](docs/compatibility.md), [per-utility
inventory](docs/compatibility-matrix.md), and [Windows compatibility guide](docs/windows-compatibility.md)
for test scope, platform behavior, and coverage status.

## Build and run

Use a compiler revision that satisfies `zov.toml` (currently `zovc >= 0.11.0`). The Zov 0.9.0 release does not meet that requirement; align the manifest and verify compatibility before changing this pin. Then run:

```sh
zovc check
zovc build
./target/zovutils cat README.md
./target/zovutils wc -l README.md
```

To install `zovutils` and its command symlinks under `/usr/local/bin`:

```sh
make install
```

Set `PREFIX` to install elsewhere, for example `make install PREFIX="$HOME/.local"`.

## Development and parity tests

Run the unit and GNU parity suites with:

```sh
make unit
GNU_COREUTILS_DIR=/path/to/gnu-coreutils-9.12/bin make parity
```

Or run both with `make test`. The parity runner requires GNU Coreutils 9.12,
sets `LC_ALL=C`, `TZ=UTC0`, `COLUMNS=80`, and `LINES=24` for base cases, and compares stdout, stderr, and
exit status byte-for-byte. Locale-sensitive `wc` and diagnostic cases also run
under an installed UTF-8 locale.

On Linux with Clang, run the sanitizer parity suite with:

```sh
GNU_COREUTILS_DIR=/path/to/gnu-coreutils-9.12/bin make asan-parity
```

Command cases live in separate Python scripts under `tests/parity/`; shared
fixtures and comparison helpers live beside them. On Linux, `help_util` checks
all 104 executable names through multicall and symlink dispatch. The shared
help implementations in `src/shared/help.zov` are generated from the pinned GNU
oracle's canonical C-locale output. Regenerate them with
`python3 scripts/generate_help.py --gnu-dir /path/to/gnu-coreutils-9.12/bin`,
or append `--check` to verify the checked-in file without rewriting it.

CI builds GNU Coreutils 9.12 from its checksum-verified release archive and
runs the same checks across the supported platform matrix.

## Benchmarks

Run high-throughput streaming and latency benchmarks against GNU Coreutils 9.12:

```sh
make bench
```

Or run with `--quick` for a fast evaluation pass:

```sh
python3 tests/bench/run.py --quick
```

## Roadmap

1. **Shell basics:** `basename`, `dirname`, `echo`, `env`, `false`, `printenv`,
   `printf`, `pwd`, `seq`, `sleep`, `test`, `true`, and `yes`.
2. **Text processing:** `cut`, `paste`, `sort`, `uniq`, `tr`, `expand`,
   `unexpand`, `nl`, `fold`, `fmt`, `join`, `comm`, `csplit`, `split`, `tac`,
   and `od`.
3. **Filesystem operations:** file and directory creation, copying, moving,
   linking, removal, installation, path resolution, permissions, and metadata.
4. **Data and system utilities:** checksums, encoding, numeric conversion,
   date and time, identity, environment, and host information.
5. **Specialized utilities:** device and terminal tools, buffering,
   privilege-sensitive commands, and the remaining GNU 9.12 utilities.

## Versioning Policy

`zovutils` follows semantic versioning within the `0.x` series:
- **`0.X.0` (Minor updates)**: Marks major feature additions, new tool implementations, major platform compatibility milestones (e.g., native Windows support), benchmark test suites, or architecture overhauls.
- **`0.X.Y` (Patch updates)**: Marks bug fixes, GNU parity adjustments, performance optimizations, documentation improvements, and maintenance releases.

## AI usage and authorship

The human maintainer defines the project's direction and reviews changes with a chatbot or coding agent. Agents implement substantial portions of the utilities, parity tests, documentation, and other repository work under human direction and review. Human review does not establish audited GNU compatibility or production readiness.

[Contributing guide](CONTRIBUTING.md)

[Zovi brand guide](https://zov-lang.pages.dev/about/brand/)
