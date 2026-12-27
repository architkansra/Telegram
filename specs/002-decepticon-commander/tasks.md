---
description: "Ordered tasks for supervised Decepticon commander"
---

# Tasks: Supervised Decepticon commander

**Input**: `spec.md` and `plan.md`

## Phase 1: Definition

- [x] T001 Record the commander specification, safety constraints, and technical plan
- [x] T002 Keep commander configuration inside the repository and use the existing brain chain

## Phase 2: Commander proposal

- [x] T003 Implement open-task selection and a Yes/No commander proposal in `decepticon_commander.py`
- [x] T004 Register the commander work and executor in `works.py` and `executors.py`

## Phase 3: Approved execution

- [x] T005 Implement one bounded repo-internal Decepticon commander plan using `llm.brain`
- [x] T006 Archive proposal/plan/failure and return clear empty-brain or failure messages

## Phase 4: Verification and convergence

- [x] T007 Add offline tests for approval gating, rejection, empty brain response, successful plan, and brain failure
- [x] T008 Run compilation and relevant unittest suites, review the diff, and check for secrets or unrelated changes
- [x] T009 Converge implementation against FR-001 through FR-008 and record any remaining live-verification limitation

## Convergence result

FR-001 through FR-008 are covered by the approval-gated commander agent, repo-internal brain executor, archive flow, and offline tests. No external Decepticon API, server, workspace, or workflow variable is required. Live brain execution still depends on the repository's configured brain credentials; no live brain run is claimed by this change.
