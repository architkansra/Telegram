# Implementation Plan: Supervised Decepticon commander

**Branch**: `vibe/decepticon-commander-4b469f` | **Date**: 2026-12-27 | **Spec**: [spec.md](./spec.md)

## Summary

Add a Decepticon commander work to the Telegram bot. The agent proposes bounded project tasks through the existing Yes/No approval queue. Only after approval does the executor ask the repository's existing `llm` brain chain for one bounded commander plan. The plan is archived, and the task is marked planned. Empty responses and failures fail closed without publishing or merging.

## Technical Context

**Language/Version**: Python 3

**Primary Dependencies**: Existing `llm` brain chain, `python-telegram-bot`, repository state/archive modules; no new dependencies

**Storage**: Existing `state/` JSON and `drafts/` archive flow

**Testing**: `python3 -m unittest` with mocked brain and archive boundaries

**Target Platform**: Existing GitHub Actions short-run Telegram bot

**Project Type**: Python bot extension

**Performance Goals**: One bounded brain plan per approved proposal; no keep-alive loop or external server

**Constraints**: Owner approval required; no auto-publish, auto-merge, secret access, public exposure, external targets, or unrestricted autopilot

**Scale/Scope**: One commander work and one focused executor

## Constitution Check

- Owner approval and fail-closed publishing: preserved through `requires_approval=True` and existing queue resolution.
- Security and state integrity: no secret values added; task text is treated as untrusted data.
- Verification and reviewable delivery: focused branch, offline tests, compilation, and draft PR.
- Simplicity and compatibility: reuse `BaseAgent`, `Proposal`, `ApprovalQueue`, `llm.brain`, and `commit_draft`.
- Spec Kit workflow: this spec, plan, and ordered tasks record the required lightweight workflow.

## Project Structure

```text
specs/002-decepticon-commander/
├── spec.md
├── plan.md
└── tasks.md

decepticon_commander.py       # proposal selection and commander agent
executors.py                  # approved repo-internal commander plan and archive
works.py                      # catalog and agent registration
tests/test_decepticon_commander.py
```

**Structure Decision**: Extend the existing root-level Python bot modules and unittest suite. No workflow variables or external Decepticon services are required.

## Complexity Tracking

No constitution violations are introduced. Live brain execution still depends on the repository's configured brain credentials and is not claimed as verified by offline tests.
