# Implementation Plan: Blood deterministic helpers batch

**Branch**: `vibe/blood-helpers-1316f5` | **Date**: 2027-01-02 | **Spec**: [spec.md](./spec.md)

## Summary

Add three pure-Blood modules for distillation helpers, Decepticon task selection, and resume snapshot rendering. Reuse existing credential redaction and adaptive fence helpers.

## Technical Context

**Language/Version**: Blood 0.0.27

**Primary Dependencies**: Existing `telegram_core` helpers (`redact_credentials`, `resume_fenced`)

**Storage**: N/A

**Testing**: `blood check --offline`, `blood lint`, `blood test --engine native --offline`, and Python `unittest`

**Constraints**: Pure deterministic logic only; no file I/O, LLM, Git subprocess, network, credentials, or publishing

## Project Structure

```text
blood/telegram_core/
├── distill.blood
├── decepticon_commander.blood
└── resume_render.blood
specs/008-blood-deterministic-helpers/
├── spec.md
├── plan.md
└── tasks.md
```
