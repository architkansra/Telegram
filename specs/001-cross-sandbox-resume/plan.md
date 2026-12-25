# Implementation Plan: Cross-sandbox resume

**Branch**: `vibe/spec-kit-adoption-697c37` | **Date**: 2026-12-25 | **Spec**: [spec.md](./spec.md)

## Summary

Extend the existing `RESTORE.md` ledger with a generated resume section and add a standard-library Python scanner. The scanner produces a fresh, secret-safe snapshot; the entrypoint tells every new sandbox how to restore and continue.

## Technical Context

**Language/Version**: Python 3 standard library

**Primary Dependencies**: Existing git CLI; optional `gh` CLI for open PRs

**Storage**: Existing repository files and `RESTORE.md`

**Testing**: `unittest`, scanner fixtures, CLI smoke checks

**Target Platform**: Linux sandbox and developer workstations

**Project Type**: Repository resume utility

**Constraints**: Read-only by default, no secrets, no background process, no automatic merge or publishing

## Constitution Check

The scanner MUST preserve `AGENTS.md`, owner approval, fail-closed state synchronization, exact-path staging, and explicit merge approval. It MUST NOT weaken any existing rule.

## Project Structure

```text
RESTORE.md                  Single entrypoint with generated resume section
resume.py                   Read-only scanner and explicit snapshot writer
tests/test_resume.py        Scanner and redaction regression tests
AGENTS.md                   Session-start and session-end resume rules
.specify/memory/constitution.md  Cross-sandbox governance rule
specs/001-cross-sandbox-resume/  Current feature spec, plan, and tasks
```

## Verification

Run focused resume tests, the full unit suite, Python compilation, and a real scanner smoke test. Restore test-generated state files before staging.
