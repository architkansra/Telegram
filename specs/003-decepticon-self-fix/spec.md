# Feature Specification: Approved Decepticon self-fix flow

**Feature Branch**: `vibe/decepticon-self-fix-4b469f`

**Created**: 2026-12-27

**Status**: Ready for review

**Input**: User description: Failed tasks should let Decepticon create a patch/design, run tests, push a branch, and open a draft PR, with owner Yes/No approval for every real action.

## User Scenarios & Testing

### User Story 1 - Patch design requires approval (Priority: P1)

The owner approves a failed task before Decepticon generates a unified patch and archives it as a draft.

**Independent Test**: Approve a stage-1 proposal with a mocked brain response and verify that only patch generation/archive and a follow-up approval card occur.

### User Story 2 - Apply and test require approval (Priority: P1)

After patch approval, the owner approves applying the patch in an isolated worktree and running offline tests.

**Independent Test**: Verify patch application and tests run in a temporary worktree; failing tests do not produce a branch-push approval.

### User Story 3 - Branch push requires approval (Priority: P1)

After tests pass, the owner separately approves pushing a new `vibe/self-fix-*` branch.

**Independent Test**: Verify the executor pushes exactly one approved branch and then requests draft-PR approval.

### User Story 4 - Draft PR requires approval (Priority: P1)

The owner separately approves opening the draft PR after the branch exists.

**Independent Test**: Verify a draft PR is created through the GitHub API and the task is marked planned only after PR creation.

## Requirements

### Functional Requirements

- **FR-001**: Every self-fix stage MUST use a separate `ApprovalQueue` proposal with `requires_approval=True`.
- **FR-002**: Stage 1 MUST generate and archive a unified patch without applying it.
- **FR-003**: Stage 2 MUST apply the patch only in a temporary worktree and run offline tests; failed tests MUST NOT produce a branch-push proposal.
- **FR-004**: Stage 3 MUST push exactly one new `vibe/self-fix-*` branch after separate owner approval.
- **FR-005**: Stage 4 MUST create a draft PR through the GitHub API after separate owner approval.
- **FR-006**: Patches MUST be limited to 5 safe source/test/documentation files and MUST reject workflow, secret, state, bank, draft, article, asset, rename, binary, and secret-like content.
- **FR-007**: The executor MUST NOT use `git add -A`, auto-merge, auto-publish, or unrestricted autopilot.
- **FR-008**: Missing token, invalid patch, git failure, test failure, or API failure MUST fail closed and preserve a draft/archive.
- **FR-009**: The task MUST be marked planned only after successful draft PR creation.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Offline tests prove each stage requires its own approval and rejection does not advance the flow.
- **SC-002**: Offline tests prove unsafe patches are rejected before any git command runs.
- **SC-003**: Offline tests prove test failure stops before branch push and PR creation.
- **SC-004**: Offline tests prove branch push and draft PR creation occur only in their approved stages.
- **SC-005**: Compilation and the full unittest suite pass without real credentials or network access.

## Assumptions

- GitHub Actions provides git, Python, and a `GITHUB_TOKEN` with contents and pull-requests write permission.
- Live brain, git, push, and GitHub API execution are not claimed by offline tests.
- Existing owner approval and state validation remain authoritative.
