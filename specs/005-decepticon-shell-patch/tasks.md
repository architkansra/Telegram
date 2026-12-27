---
description: "Ordered tasks for Decepticon shell-script patch support"
---

# Tasks: Decepticon shell-script patch support

**Input**: `spec.md` and `plan.md`

## Phase 1: Implementation

- [x] T001 Reproduce the `.sh` patch validation failure
- [x] T002 Allow `.sh` files in `SAFE_SUFFIXES`
- [x] T003 Add the `scripts/install_dependencies.sh` regression test

## Phase 2: Verification and convergence

- [x] T004 Run compilation and the full unittest suite
- [x] T005 Review the diff, confirm safety guards are unchanged, and deliver through a pull request

## Convergence result

FR-001 through FR-003 are covered by `.sh` suffix support and the focused regression test. The original `scripts/install_dependencies.sh` validation reproduction now passes, existing patch guards remain unchanged, and all 166 offline tests pass.
