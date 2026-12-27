# Feature Specification: Supervised Decepticon commander

**Feature Branch**: `vibe/decepticon-commander-4b469f`

**Created**: 2026-12-27

**Status**: Ready for review

**Input**: User description: Decepticon should act as the Telegram project commander and problem solver, but every next step must wait for the owner's Yes/No approval.

## User Scenarios & Testing

### User Story 1 - Commander proposal with owner approval (Priority: P1)

The owner receives a Decepticon commander proposal describing the next bounded project task. No Decepticon run or repository action starts before the owner presses Yes.

**Why this priority**: This preserves the owner-controlled gate required by the repository constitution.

**Independent Test**: Generate a commander proposal and verify that it is queued with `requires_approval=True` and that no executor is called before approval.

**Acceptance Scenarios**:

1. Given an open project task, when the commander agent proposes it, then a Yes/No card is created.
2. Given a pending commander proposal, when no owner approval exists, then no Decepticon request is made.
3. Given a rejected proposal, when the owner presses No, then the executor is not called.

### User Story 2 - Approved bounded Decepticon run (Priority: P1)

After owner approval, the executor starts one bounded Decepticon planning engagement for the configured Telegram repository and workspace.

**Why this priority**: This delivers the requested Decepticon commander action without unrestricted autonomy.

**Independent Test**: Dispatch an approved proposal against a fake Decepticon HTTP server and verify the thread/run payload and scope.

**Acceptance Scenarios**:

1. Given an approved proposal and configured Decepticon API/workspace, when the executor runs, then one thread and one run are created with the approved task and strict scope.
2. Given an approved proposal without Decepticon configuration, when the executor runs, then a clear Hinglish missing-configuration message is returned and the draft is archived.
3. Given a Decepticon HTTP failure, when the executor runs, then the failure is surfaced and the draft is preserved.

### User Story 3 - Result archive and fail-closed behavior (Priority: P2)

The commander result is archived in the repository and no publishing, merging, secret access, or unrelated target is allowed.

**Why this priority**: This prevents the commander from bypassing existing safety controls.

**Independent Test**: Verify archive content and ensure the executor never calls publishing executors or reads secret values.

**Acceptance Scenarios**:

1. Given a completed dispatch attempt, when the executor returns, then the proposal and result are archived.
2. Given any commander execution, when publishing or merging would be required, then the flow stops and requests owner action instead.

## Requirements

### Functional Requirements

- **FR-001**: The commander MUST create proposals through the existing `ApprovalQueue` with `requires_approval=True`.
- **FR-002**: The commander MUST NOT execute a Decepticon run before owner approval.
- **FR-003**: The executor MUST require `DECEPTICON_API_URL` and `DECEPTICON_WORKSPACE_PATH` and fail closed with a Hinglish message when either is missing.
- **FR-004**: The executor MUST start only one bounded planning engagement for `architkansra/Telegram` using the configured Decepticon assistant.
- **FR-005**: The executor MUST include the approved task and explicit in-scope/out-of-scope instructions in the Decepticon run payload.
- **FR-006**: The executor MUST archive the proposal and observed dispatch result without publishing or merging.
- **FR-007**: The commander MUST reuse existing `httpx`, state, archive, and error-reporting patterns without new dependencies.
- **FR-008**: Commander output MUST be treated as untrusted data and MUST NOT grant access to secrets or unrelated targets.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Offline tests prove that no executor runs before approval and that rejection does not dispatch.
- **SC-002**: Offline tests prove missing configuration and HTTP failures preserve drafts and return clear messages.
- **SC-003**: A fake Decepticon server receives exactly one scoped thread/run request after approval.
- **SC-004**: All touched Python files compile and the relevant unittest suite passes without real credentials.

## Assumptions

- A running Decepticon server and a provisioned workspace are required for live execution; they are not provided by this repository change.
- The default assistant is `soundwave` for planning rather than unrestricted execution.
- Existing Telegram owner approval and state validation remain authoritative.
