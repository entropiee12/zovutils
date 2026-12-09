#!/usr/bin/env python3
"""Classify PR changes conservatively for the zovutils parity workflow."""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Sequence


DOC_PATHS = ("README.md", "docs/")


def changed_paths(raw: bytes) -> list[str]:
    fields = raw.split(b"\0")
    paths: list[str] = []
    index = 0
    while index < len(fields) and fields[index]:
        status = fields[index].decode("ascii")
        index += 1
        count = 2 if status.startswith(("R", "C")) else 1
        for _ in range(count):
            if index >= len(fields) or not fields[index]:
                raise ValueError("incomplete NUL-delimited Git diff")
            paths.append(fields[index].decode("utf-8", "surrogateescape"))
            index += 1
    return paths


def is_docs_only(paths: Sequence[str]) -> bool:
    return bool(paths) and all(
        path == DOC_PATHS[0]
        or (path.startswith(DOC_PATHS[1]) and path.endswith(".md"))
        for path in paths
    )


def classify(base: str, head: str, event: str) -> tuple[str, bool]:
    if event != "pull_request":
        return "full", True
    if not base or not head or set(base) == {"0"} or set(head) == {"0"}:
        return "full", False
    try:
        subprocess.run(
            ["git", "fetch", "--no-tags", "--depth=1", "origin", base],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        result = subprocess.run(
            ["git", "diff", "--name-status", "-z", "--find-renames", base, head],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        paths = changed_paths(result.stdout)
        return ("docs" if is_docs_only(paths) else "full"), True
    except (OSError, subprocess.SubprocessError, ValueError, UnicodeError):
        return "full", False


def self_test() -> None:
    assert changed_paths(b"M\0README.md\0D\0docs/old.md\0") == ["README.md", "docs/old.md"]
    assert changed_paths(b"R100\0docs/old.md\0src/new.zov\0") == ["docs/old.md", "src/new.zov"]
    assert is_docs_only(["README.md", "docs/guide.md"])
    assert not is_docs_only(["README.md", "src/main.zov"])
    assert not is_docs_only([".github/workflows/parity.yml"])
    try:
        changed_paths(b"R100\0docs/old.md\0")
    except ValueError:
        pass
    else:
        raise AssertionError("incomplete rename record was accepted")


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return 0
    mode, trusted = classify(
        os.environ.get("BASE_SHA", ""),
        os.environ.get("HEAD_SHA", ""),
        os.environ.get("EVENT_NAME", ""),
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"mode={mode}\ntrusted={'true' if trusted else 'false'}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
