---
description: "Tasks for cross-sandbox resume"
---

# Tasks: Cross-sandbox resume

**Input**: `spec.md` and `plan.md`

## Phase 1: Definition

- [x] T001 Record the resume requirements and technical plan
- [x] T002 Define the single `RESTORE.md` entrypoint and read-only scanner contract

## Phase 2: Implementation

- [x] T003 Implement `resume.py` git, rules, state, task, and optional PR scanning
- [x] T004 Add secret-safe redaction and generated `RESTORE.md` updates
- [x] T005 Add resume instructions to `AGENTS.md` and the Spec Kit constitution
- [x] T006 Add focused scanner and resume-document regression tests

## Phase 3: Verification and delivery

- [x] T007 Run focused tests, full suite, compilation, and scanner smoke checks
- [x] T008 Restore test-generated state and review the final diff
- [x] T009 Update draft PR #61 without merging

## Phase 4: Convergence

- [x] T010 Assess the implementation against the spec and append any missing tasks

## Convergence result

FR-001 through FR-005 and SC-001 through SC-003 are covered by the scanner, entrypoint documentation, redaction tests, and offline/online smoke checks. No additional tasks are required.
