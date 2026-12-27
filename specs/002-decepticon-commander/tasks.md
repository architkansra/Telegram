---
description: "Ordered tasks for supervised Decepticon commander"
---

# Tasks: Supervised Decepticon commander

**Input**: `spec.md` and `plan.md`

## Phase 1: Definition

- [x] T001 Record the commander specification, safety constraints, and technical plan
- [x] T002 Add Decepticon API, workspace, assistant, and scan-mode configuration plus `bot.yml` variable wiring

## Phase 2: Commander proposal

- [x] T003 Implement open-task selection and a Yes/No commander proposal in `decepticon_commander.py`
- [x] T004 Register the commander work and executor in `works.py` and `executors.py`

## Phase 3: Approved execution

- [x] T005 Implement one bounded Decepticon thread/run dispatch with strict scope
- [x] T006 Archive proposal/result and return clear missing-config or failure messages

## Phase 4: Verification and convergence

- [x] T007 Add offline tests for approval gating, rejection, missing configuration, dispatch payload, and HTTP failure
- [x] T008 Run compilation and relevant unittest suites, review the diff, and check for secrets or unrelated changes
- [x] T009 Converge implementation against FR-001 through FR-008 and record any remaining live-verification limitation

## Convergence result

FR-001 through FR-008 are covered by the approval-gated commander agent, scoped Decepticon dispatch adapter, configuration checks, archive flow, and offline tests. Live execution still requires a running Decepticon server and a provisioned workspace; no live Decepticon run is claimed by this change.
