# Implementation Plan: Blood core rewrite

**Branch**: `vibe/blood-rewrite-88dab2` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

## Summary

Build an incremental pure-Blood rewrite covering Telegram control flow and the pure pipeline rules, while preserving Python until each replacement has parity tests.

## Technical Context

**Language/Version**: Blood 0.0.27

**Primary Dependencies**: Blood standard library only; no new packages or FFI

**Testing**: `blood check`, `blood lint`, and `blood test --engine vm` from `blood/`, plus the existing offline Python suite where relevant

## Constitution Check

- Owner approval remains fail-closed; unknown callback actions cannot resolve proposals.
- Secrets remain dummy test values only; no real credentials or publishing are used.
- Existing Python files remain intact until their Blood replacements are verified.
- Delivery uses the existing focused branch and draft pull request; merging requires explicit owner approval.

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
    ├── result.blood
    ├── scheduler.blood
    ├── state.blood
    ├── research.blood
    ├── quality.blood
    ├── warmup.blood
    ├── publishing.blood
    ├── content.blood
    ├── manager.blood
    └── campaign.blood
```
