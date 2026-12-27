# Implementation Plan: Decepticon shell-script patch support

**Branch**: `vibe/decepticon-shell-patch-4b469f` | **Date**: 2026-12-27 | **Spec**: [spec.md](./spec.md)

## Summary

Allow `.sh` files in the existing Decepticon self-fix patch validator and add a focused regression test for `scripts/install_dependencies.sh`.

## Technical Context

**Language/Version**: Python 3

**Primary Dependencies**: Existing Python standard library and repository tests; no new dependencies

**Testing**: `python3 -m py_compile` and `python3 -m unittest discover -s tests`

## Constitution Check

- Owner approval and all existing patch guards remain unchanged.
- The change is limited to one safe suffix and one regression test.
- Delivery uses a focused branch and pull request; merging requires explicit owner approval.

## Project Structure

```text
specs/005-decepticon-shell-patch/
├── spec.md
├── plan.md
└── tasks.md

decepticon_self_fix.py          # allow .sh suffix
tests/test_decepticon_self_fix.py  # shell-script regression test
```
