---
description: "Ordered tasks for the incremental Blood core rewrite"
---

# Tasks: Blood core rewrite

**Input**: `spec.md` and `plan.md`

## Phase 1: Verified core

- [x] T001 Create the Blood workspace and `telegram_core` package
- [x] T002 Implement Telegram command parsing and malformed-input handling
- [x] T003 Implement proposal queue, strict callbacks, redaction, and result/retry rules
- [x] T004 Run `blood check`, `blood lint`, and VM tests

## Phase 2: Remaining migration

- [ ] T005 Port scheduler, state persistence, research, generation, QA, and executor modules incrementally
- [ ] T006 Port Telegram network transport and publishing integrations without real credentials in tests
- [ ] T007 Run Python regression tests and Blood tests together before removing any Python implementation
- [ ] T008 Review the complete diff and deliver through a draft pull request

## Convergence result

The verified core is complete. The full project migration remains in progress; no Python implementation has been removed and no live publishing or merging has been performed.
