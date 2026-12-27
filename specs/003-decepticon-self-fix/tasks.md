---
description: "Ordered tasks for approved Decepticon self-fix flow"
---

# Tasks: Approved Decepticon self-fix flow

**Input**: `spec.md` and `plan.md`

## Phase 1: Definition

- [x] T001 Record four-stage self-fix specification and safety constraints
- [x] T002 Implement staged executor and approval context

## Phase 2: Patch and tests

- [x] T003 Implement patch generation, extraction, validation, archive, and stage-2 follow-up
- [x] T004 Implement isolated worktree patch apply and offline tests with fail-closed test handling

## Phase 3: Branch and PR

- [x] T005 Implement approved branch push and draft PR creation with final task marking

## Phase 4: Verification and convergence

- [x] T006 Add offline tests for every stage, unsafe patches, test failure, and approval gating
- [x] T007 Run compilation and full unittest suite, review diff, and check for secrets or unrelated changes
- [x] T008 Converge against FR-001 through FR-009 and deliver through draft PR with CI monitoring

## Convergence result

FR-001 through FR-009 are covered by four independent approval proposals, strict patch validation, isolated worktree tests, approved branch push, and approved draft PR creation. Offline tests cover every stage and failure stop. Live brain, git push, and GitHub API execution remain unverified until an owner approves a real self-fix run.
