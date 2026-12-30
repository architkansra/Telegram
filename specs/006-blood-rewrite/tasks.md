---
description: "Ordered tasks for the incremental Blood rewrite"
---

# Tasks: Blood rewrite

**Input**: `spec.md` and `plan.md`

## Phase 1: Verified core and pure pipeline

- [x] T001 Create the Blood workspace and `telegram_core` package
- [x] T002 Implement Telegram command parsing and malformed-input handling
- [x] T003 Implement proposal queue, strict callbacks, redaction, and result/retry rules
- [x] T004 Implement scheduler, state counters, research, QA, warmup, publishing, content, manager, and campaign pure logic
- [x] T005 Run `blood check`, `blood lint`, and VM tests (32 passing)

## Phase 2: Remaining migration

- [ ] T006 Port durable state persistence and `state_guard` validation
- [ ] T007 Port Telegram network transport and AI/research provider adapters
- [ ] T008 Port publishing executors and clipping/media pipelines
- [ ] T009 Run Python regression tests and Blood tests together before removing any Python implementation
- [ ] T010 Review the complete diff and update the existing draft pull request

## Convergence result

The verified pure core and pipeline layer are complete. The full project migration remains in progress; no Python implementation has been removed, no live publishing or merging has been performed, and network/AI/durable-state/executor/workflow parity is still pending.
