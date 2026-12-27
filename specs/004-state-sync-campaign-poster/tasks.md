---
description: "Ordered tasks for campaign state sync and poster isolation"
---

# Tasks: Campaign state sync and poster isolation

**Input**: `spec.md` and `plan.md`

## Phase 1: Definition

- [x] T001 Record campaign conflict and poster duplicate root causes
- [x] T002 Implement campaign-aware merge with fail-closed ambiguity handling
- [x] T003 Exclude commander agents from poster registration and ticking

## Phase 2: Verification and convergence

- [x] T004 Add regression tests for newer campaign selection, same-topic used_by merge, ambiguous conflict, and poster filtering
- [x] T005 Run compilation and full unittest suite, review diff, and check for secrets or unrelated changes
- [x] T006 Converge against FR-001 through FR-005 and deliver through draft PR with CI monitoring

## Convergence result

FR-001 through FR-005 are covered by campaign-aware merge tests and poster agent-filter tests. Newer campaign windows resolve automatically, same-topic `used_by` values merge, equal-window conflicts still fail closed, and poster no longer ticks commander agents. Live multi-workflow sync remains to be verified by the next bot/poster runs.
