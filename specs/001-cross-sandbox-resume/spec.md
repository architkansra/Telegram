# Feature Specification: Cross-sandbox resume

**Feature Branch**: `vibe/spec-kit-adoption-697c37`

**Created**: 2026-12-25

**Status**: In progress

## User Scenarios & Testing

### User Story 1 - Restore without chat history (Priority: P1)

A new sandbox must be able to restore the repository's current rules, memory, tasks, branch, and pending work without copying the previous chat.

**Independent Test**: Run the resume scanner in a fresh checkout and verify that it returns the current branch, rules, state, tasks, and open pull requests.

**Acceptance Scenarios**:

1. Given a repository checkout, when the resume entrypoint is read, then the scanner command and current resume instructions are available.
2. Given current repository state, when the scanner runs, then it returns a fresh snapshot without requiring chat history.

### User Story 2 - Preserve safety and secrets (Priority: P1)

Resume must not bypass owner approval, state validation, or secret handling.

**Independent Test**: Inspect scanner output with synthetic credential-like values and verify that they are redacted or omitted.

**Acceptance Scenarios**:

1. Given pending state, when the snapshot is generated, then approval remains owner-controlled and no credential values are emitted.
2. Given a write request, when the snapshot is saved, then only the resume document changes.

## Requirements

- **FR-001**: `RESTORE.md` MUST be the single cross-sandbox entrypoint with current resume instructions.
- **FR-002**: `resume.py` MUST scan git state, rules, project memory, pending tasks, Spec Kit artifacts, and optionally open pull requests.
- **FR-003**: Scanner output MUST omit credentials and MUST NOT modify application state during a read-only scan.
- **FR-004**: Each session MUST refresh the snapshot with `python3 resume.py --write` before delivery when resume-relevant state changed.
- **FR-005**: New sandboxes MUST be told to use the entrypoint; repository files alone MUST NOT be described as automatically starting a sandbox.

## Success Criteria

- **SC-001**: A new sandbox can run one documented command and receive a current, actionable resume snapshot.
- **SC-002**: The snapshot includes current rules, git state, pending approvals/tasks, Spec Kit tasks, and open PRs when available.
- **SC-003**: Scanner and resume-document tests pass without real credentials or network access.

## Assumptions

- The new sandbox has a repository checkout and Python 3; `gh` is optional for open-PR discovery.
- A repository cannot autonomously create or trigger a new sandbox; the entrypoint must be read or invoked explicitly.
- Existing `CHECKPOINT.md`, `state/state.json`, and Spec Kit constitution remain the source of truth.
