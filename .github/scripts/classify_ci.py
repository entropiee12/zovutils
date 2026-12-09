#!/usr/bin/env python3
"""Classify PR changes conservatively for the zovutils parity workflow."""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Sequence
from unittest.mock import patch


DOC_PATHS = ("README.md", "docs/")


def changed_paths(raw: bytes) -> list[str]:
    if not raw:
        return []
    fields = raw.split(b"\0")
    if fields[-1] != b"":
        raise ValueError("unterminated NUL-delimited Git diff")
    paths: list[str] = []
    index = 0
    end = len(fields) - 1
    while index < end:
        token = fields[index].decode("ascii")
        index += 1
        if token in {"A", "D", "M", "T", "U", "X", "B"}:
            count = 1
        elif len(token) in (2, 3, 4) and token[0] in "RC" and token[1:].isdigit():
            score = int(token[1:])
            if score > 100:
                raise ValueError(f"invalid rename/copy score: {token}")
            count = 2
        else:
            raise ValueError(f"unknown or malformed Git status: {token!r}")
        for _ in range(count):
            if index >= end or not fields[index]:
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
    assert changed_paths(b"C075\0docs/source.md\0docs/copy.md\0") == ["docs/source.md", "docs/copy.md"]
    assert changed_paths(b"D\0README.md\0") == ["README.md"]
    assert is_docs_only(["README.md", "docs/guide.md"])
    assert not is_docs_only(["README.md", "src/main.zov"])
    assert not is_docs_only([".github/workflows/parity.yml"])
    malformed = (
        b"R100\0docs/old.md\0",  # missing second path
        b"M\0README.md\0\0garbage\0",  # empty record before trailing data
        b"Z\0README.md\0",  # unsupported status
        b"R101\0old\0new\0",  # out-of-range score
        b"Rxx\0old\0new\0",  # nonnumeric score
        b"C101\0source\0copy\0",  # malformed copy score
        b"C100\0source\0",  # incomplete copy record
        b"M\0README.md",  # missing final NUL terminator
    )
    for data in malformed:
        try:
            changed_paths(data)
        except (ValueError, UnicodeError):
            pass
        else:
            raise AssertionError(f"malformed name-status data was accepted: {data!r}")

    for data in malformed:
        completed = subprocess.CompletedProcess([], 0, stdout=data)
        with patch("subprocess.run", side_effect=[subprocess.CompletedProcess([], 0), completed]):
            assert classify("a" * 40, "b" * 40, "pull_request") == ("full", False)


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
