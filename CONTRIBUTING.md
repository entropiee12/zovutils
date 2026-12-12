# Contributing to zovutils

Read the [README](README.md) for setup and repository-specific commands. Create a topic branch from `master` and send changes through a pull request. Keep commits focused and include regression coverage for behavior changes.

## Verification

Run `make unit`. For command behavior changes, run the applicable parity checks described in the README and identify the oracle version and platform.

With this repository cloned beside `zov`, run `cd ../zov && python3 ./pr_ready.py` from this repository’s root before opening or updating a pull request. Use this repository’s pinned compiler for its own checks. If the pin predates `pr_ready.py`, run the script from the current compiler checkout and record both revisions.

## Optional Codex support

Codex agent roles and skills are optional and do not replace this repository's normal build or review process. See the [ZOV Codex setup guide](https://github.com/entropiee12/zov/blob/master/docs/codex/README.md)
for setup and usage.

## Pull request standard

- Use a title that states the change and explain why it is needed. Link the relevant Linear or GitHub issue when one exists.
- Describe changes to user-facing behavior, formats, or supported versions. List any companion PRs and their merge order.
- Record the commands you ran and their outcomes. Include relevant compiler revisions, platforms, and any failures or verification gaps.
- Disclose material AI assistance and specify what you personally reviewed or verified.
- Keep unrelated edits, generated binaries, local paths, and secrets out of the diff. Resolve review feedback and check CI before merging.

## GitHub releases

Use this order for each GitHub release description: link to the full version changelog in `entropiee12/zov-docs` first; list the included commits next, each as a shortened linked hash and commit subject only; finish with a `Thanks` list of contributor GitHub usernames only. Do not describe individual contributions or repeat the changelog. Keep the full release breakdown in the documentation changelog.
