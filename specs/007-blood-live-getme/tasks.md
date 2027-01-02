---
description: "Ordered tasks for the controlled Blood live getMe workflow"
---

# Tasks: Controlled Blood live getMe workflow

**Input**: `spec.md` and `plan.md`

## Phase 1: Specification and workflow

- [x] T001 Create `specs/007-blood-live-getme/spec.md` and `plan.md`
- [x] T002 Add `.github/workflows/blood-live-getme.yml` with toolchain setup, package fetch, token-presence check, and controlled `blood run telegram_live.main`
- [x] T003 Validate workflow YAML and confirm the token is referenced only through GitHub Actions secrets

## Phase 2: Delivery and live verification

- [x] T004 Commit and push the focused changes to `vibe/blood-rewrite-88dab2`
- [x] T005 Dispatch `blood-live-getme.yml` and verify successful getMe without token exposure
