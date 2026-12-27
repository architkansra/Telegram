# Implementation Plan: Approved Decepticon self-fix flow

**Branch**: `vibe/decepticon-self-fix-4b469f` | **Date**: 2026-12-27 | **Spec**: [spec.md](./spec.md)

## Summary

Extend the Decepticon commander into a four-stage approved self-fix flow. Each stage creates a new Yes/No proposal through the existing approval queue. The executor validates and archives a patch, applies/tests it in an isolated worktree, pushes one approved branch, and creates one draft PR only after the final approval.

## Technical Context

**Language/Version**: Python 3

**Primary Dependencies**: Existing `llm` brain chain, `httpx`, git, repository approval/state/archive modules; no new Python dependencies

**Storage**: Existing proposal payloads, `state/` JSON, and `drafts/` archive flow

**Testing**: `python3 -m unittest` with mocked brain, git, archive, follow-up, and GitHub API boundaries

**Target Platform**: Existing GitHub Actions short-run Telegram bot

**Project Type**: Python bot extension

**Performance Goals**: Bounded patch and test run per approved stage; no keep-alive loop

**Constraints**: Separate owner approval per real action; no auto-merge, auto-publish, secret access, workflow edits, state edits, or unrestricted autopilot

**Scale/Scope**: One self-fix work and one focused staged executor

## Constitution Check

- Owner approval: four independent Yes/No gates.
- Security and state integrity: strict patch path/suffix/secret guards and isolated worktrees.
- Verification and reviewable delivery: focused branch, offline tests, compilation, draft PR, and CI monitoring.
- Simplicity and compatibility: reuse `ApprovalQueue`, `Proposal`, `llm.brain`, `httpx`, and existing archive flow.
- Spec Kit workflow: spec, plan, and ordered tasks recorded.

## Project Structure

```text
specs/003-decepticon-self-fix/
├── spec.md
├── plan.md
└── tasks.md

decepticon_commander.py       # stage-1 self-fix proposal
decepticon_self_fix.py        # staged patch/test/branch/PR executor
executors.py                  # approval context and stage delegation
works.py                      # register approval context
.github/workflows/bot.yml     # pull-requests write permission
tests/test_decepticon_self_fix.py
```

**Structure Decision**: Keep staged self-fix logic in a focused module and reuse the existing commander/approval architecture.

## Complexity Tracking

No constitution violations are introduced. Live brain, git push, and PR API behavior remain explicitly unverified by offline tests.
