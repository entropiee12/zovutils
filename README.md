# zovutils

[![Parity CI](https://github.com/entropiee12/zovutils/actions/workflows/parity.yml/badge.svg?branch=master)](https://github.com/entropiee12/zovutils/actions/workflows/parity.yml)
![Version 0.12.0](https://img.shields.io/badge/version-0.12.0-blue)
![Alpha](https://img.shields.io/badge/status-alpha-orange)
![GNU Coreutils target 9.12](https://img.shields.io/badge/target-GNU%20Coreutils%209.12-lightgrey)
![Zov 0.12.0](https://img.shields.io/badge/language-Zov%200.12.0-6f42c1)

`zovutils` is an alpha multicall utility suite written in Zov. Run commands as `zovutils <command>` or via installed command symlinks.

| Area | Details |
| --- | --- |
| Commands | [Per-utility inventory](docs/compatibility-matrix.md) |
| Build | Zov → C99 → libtcc |
| GNU compatibility | Targets GNU Coreutils 9.12. Uses the GNU executable as a test oracle. |
| CI targets | Linux and macOS on x86_64 and aarch64 |
| Windows | [Compatibility guide](docs/windows-compatibility.md), baselined against [Microsoft Coreutils](https://github.com/microsoft/coreutils) |

See the [compatibility policy](docs/compatibility.md) for scope and coverage.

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

## Versioning

| Version | Scope |
| --- | --- |
| `0.X.0` | New utilities, major features, or platform milestones |
| `0.X.Y` | Fixes, parity improvements, performance, docs, and maintenance |

## AI usage and authorship

The maintainer directs and reviews the project. AI assists with implementation, tests, and documentation.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution and pull request standards.
