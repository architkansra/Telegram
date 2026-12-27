# Implementation Plan: Supervised Decepticon commander

**Branch**: `vibe/decepticon-commander-4b469f` | **Date**: 2026-12-27 | **Spec**: [spec.md](./spec.md)

## Summary

Add a Decepticon commander work to the Telegram bot. The agent proposes bounded project tasks through the existing Yes/No approval queue. Only after approval does an executor create one Decepticon planning thread/run through the configured LangGraph-compatible HTTP API. Missing configuration, HTTP failures, and incomplete results fail closed and preserve drafts.

## Technical Context

**Language/Version**: Python 3

**Primary Dependencies**: Existing `httpx`, `python-telegram-bot`, repository state/archive modules; no new dependencies

**Storage**: Existing `state/` JSON and `drafts/` archive flow

**Testing**: `python3 -m unittest` with fake HTTP and archive boundaries

**Target Platform**: Existing GitHub Actions short-run Telegram bot

**Project Type**: Python bot extension

**Performance Goals**: One bounded dispatch per approved proposal; no keep-alive loop

**Constraints**: Owner approval required; no auto-publish, auto-merge, secret access, public exposure, or unrelated targets

**Scale/Scope**: One commander work and one focused executor

## Constitution Check

- Owner approval and fail-closed publishing: preserved through `requires_approval=True` and existing queue resolution.
- Security and state integrity: no secret values added; configuration uses environment variables only.
- Verification and reviewable delivery: focused branch, offline tests, compilation, and draft PR.
- Simplicity and compatibility: reuse `BaseAgent`, `Proposal`, `ApprovalQueue`, `httpx`, and `commit_draft`.
- Spec Kit workflow: this spec, plan, and ordered tasks record the required lightweight workflow.

## Project Structure

```text
specs/002-decepticon-commander/
├── spec.md
├── plan.md
└── tasks.md

decepticon_commander.py       # proposal selection and commander agent
config.py                     # Decepticon environment settings
.github/workflows/bot.yml     # pass Decepticon repository variables to run-once
executors.py                  # approved Decepticon dispatch and archive
works.py                      # catalog and agent registration
tests/test_decepticon_commander.py
```

**Structure Decision**: Extend the existing root-level Python bot modules and unittest suite.

## Complexity Tracking

No constitution violations are introduced. The live Decepticon server and provisioned workspace remain external prerequisites and are not simulated as successfully verified.
