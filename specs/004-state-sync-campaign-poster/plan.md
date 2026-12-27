# Implementation Plan: Campaign state sync and poster isolation

**Branch**: `vibe/state-sync-self-fix-4b469f` | **Date**: 2026-12-27 | **Spec**: [spec.md](./spec.md)

## Summary

Add a campaign-specific three-way merge rule to `state_guard.py` so concurrent campaign updates resolve to the newer/active window while ambiguous equal-window conflicts still fail closed. Also filter commander-kind agents out of `poster.py` so only the main bot creates commander proposals.

## Technical Context

**Language/Version**: Python 3

**Primary Dependencies**: Existing `state_guard`, `poster`, `works`, and unittest modules; no new dependencies

**Storage**: Existing `state/state.json` campaign object

**Testing**: `python3 -m unittest` with direct merge tests and poster agent-selection tests

**Target Platform**: Existing GitHub Actions bot and poster workflows

**Project Type**: Python bug fix

**Performance Goals**: Reduce repeated state-sync failures and duplicate commander proposals

**Constraints**: No ours/theirs checkout, scrub, base64, auto-merge, or weakening of fail-closed validation

**Scale/Scope**: Two focused source changes and regression tests

## Constitution Check

- Root-cause and minimal change: fixes the observed campaign merge exception and duplicate poster tick.
- Security and state integrity: ambiguous conflicts still fail closed; validation remains unchanged.
- Verification and reviewable delivery: focused branch, regression tests, full suite, draft PR, and CI monitoring.
- Simplicity and compatibility: reuse existing merge and agent-selection patterns.
- Spec Kit workflow: spec, plan, and ordered tasks recorded.

## Project Structure

```text
specs/004-state-sync-campaign-poster/
├── spec.md
├── plan.md
└── tasks.md

state_guard.py          # campaign-aware merge rule
poster.py               # commander exclusion from posting agents
tests/test_state_guard.py
tests/test_poster.py
```

**Structure Decision**: Extend existing state merge and poster modules without changing public APIs.

## Complexity Tracking

No constitution violations are introduced. Live multi-workflow state sync is not claimed as verified by offline tests.
