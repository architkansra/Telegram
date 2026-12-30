# Implementation Plan: Blood core rewrite

**Branch**: `vibe/blood-rewrite-88dab2` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

## Summary

Start an incremental pure-Blood rewrite with typed Telegram commands, approvals, callback validation, credential redaction, and result/retry rules.

## Technical Context

**Language/Version**: Blood 0.0.27

**Primary Dependencies**: Blood standard library only; no new packages or FFI

**Testing**: `blood check`, `blood lint`, and `blood test --engine vm` from `blood/`

## Constitution Check

- Owner approval remains fail-closed; unknown callback actions cannot resolve proposals.
- Secrets remain dummy test values only; no real credentials or publishing are used.
- Existing Python files remain intact until their Blood replacements are verified.
- Delivery uses a focused branch and draft pull request; merging requires explicit owner approval.

## Project Structure

```text
specs/006-blood-rewrite/
├── spec.md
├── plan.md
└── tasks.md

blood/
├── workspace.blood
└── telegram_core/
    ├── package.blood
    ├── lib.blood
    ├── callback.blood
    └── result.blood
```
