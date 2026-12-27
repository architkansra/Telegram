# Feature Specification: Decepticon shell-script patch support

**Feature Branch**: `vibe/decepticon-shell-patch-4b469f`

**Created**: 2026-12-27

**Status**: Ready for review

**Input**: User description: Approved Decepticon self-fix failed because the generated patch touched `scripts/install_dependencies.sh` and the validator rejected every `.sh` file.

## User Scenarios & Testing

### User Story 1 - Safe shell-script patches are accepted (Priority: P1)

After owner approval, Decepticon must be able to propose a unified diff for a repository shell script without failing patch validation.

**Independent Test**: Validate a patch for `scripts/install_dependencies.sh` and verify that its path is returned.

### User Story 2 - Existing patch safety guards remain intact (Priority: P1)

Allowing shell scripts must not weaken blocked-path, rename, size, or secret-like content checks.

**Independent Test**: Run the existing unsafe-patch regression tests and the full offline suite.

## Requirements

### Functional Requirements

- **FR-001**: `.sh` files MUST be accepted by Decepticon patch validation.
- **FR-002**: All existing blocked-path, rename, patch-size, file-count, and secret-like content guards MUST remain unchanged.
- **FR-003**: A regression test MUST cover the exact `scripts/install_dependencies.sh` failure.

## Success Criteria

### Measurable Outcomes

- **SC-001**: The original shell-script patch validation reproduction passes.
- **SC-002**: Compilation and the full unittest suite pass without real credentials or network access.

## Assumptions

- Shell scripts remain subject to the same owner approvals, isolated worktree tests, and draft-PR flow as other safe source files.
