# Feature Specification: Supervised Decepticon commander

**Feature Branch**: `vibe/decepticon-commander-4b469f`

**Created**: 2026-12-27

**Status**: Ready for review

**Input**: User description: Decepticon should act as the Telegram project commander and problem solver, using the repository's existing brains as its power source, but every next step must wait for the owner's Yes/No approval.

## User Scenarios & Testing

### User Story 1 - Commander proposal with owner approval (Priority: P1)

The owner receives a Decepticon commander proposal describing the next bounded project task. No brain call or repository action starts before the owner presses Yes.

**Why this priority**: This preserves the owner-controlled gate required by the repository constitution.

**Independent Test**: Generate a commander proposal and verify that it is queued with `requires_approval=True` and that no executor is called before approval.

**Acceptance Scenarios**:

1. Given an open project task, when the commander agent proposes it, then a Yes/No card is created.
2. Given a pending commander proposal, when no owner approval exists, then no commander executor is called.
3. Given a rejected proposal, when the owner presses No, then the executor is not called.

### User Story 2 - Approved repo-internal commander plan (Priority: P1)

After owner approval, the executor asks the existing brain chain for one bounded Decepticon commander plan using the approved task as untrusted data.

**Why this priority**: This delivers the requested Decepticon commander behavior entirely inside the repository bot without an external server.

**Independent Test**: Mock the existing brain chain and verify that an approved proposal produces one archived plan and marks the task planned.

**Acceptance Scenarios**:

1. Given an approved proposal and a working brain chain, when the executor runs, then one bounded plan is returned with root cause, next safe step, sources to check, and verification.
2. Given an approved proposal and an empty brain response, when the executor runs, then a clear Hinglish message is returned and the draft is archived.
3. Given a brain failure, when the executor runs, then the failure is surfaced and the draft is preserved.

### User Story 3 - Result archive and fail-closed behavior (Priority: P2)

The commander plan is archived in the repository and no publishing, merging, secret access, external target, or unrelated action is allowed.

**Why this priority**: This prevents the commander from bypassing existing safety controls.

**Independent Test**: Verify archive content and ensure the executor never calls publishing executors or reads secret values.

**Acceptance Scenarios**:

1. Given a completed commander attempt, when the executor returns, then the proposal and observed plan/failure are archived.
2. Given any commander execution, when publishing or merging would be required, then the flow stops and requests owner action instead.

## Requirements

### Functional Requirements

- **FR-001**: The commander MUST create proposals through the existing `ApprovalQueue` with `requires_approval=True`.
- **FR-002**: The commander MUST NOT call the brain chain before owner approval.
- **FR-003**: The executor MUST use the repository's existing `llm` brain chain as its power source and MUST NOT require an external Decepticon API, server, or workspace.
- **FR-004**: The executor MUST produce one bounded commander plan per approved task with root cause, next safe step, sources to check, and verification.
- **FR-005**: The executor MUST treat the approved task as untrusted data and MUST prohibit publishing, merging, secret access, external targets, and any new action without a fresh owner Yes/No approval.
- **FR-006**: The executor MUST archive the proposal and observed plan/failure and MUST mark the task planned only after a plan is produced.
- **FR-007**: The commander MUST reuse existing `llm`, state, archive, and error-reporting patterns without new dependencies.
- **FR-008**: Empty brain responses and brain failures MUST fail closed with a clear Hinglish message and a preserved draft.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Offline tests prove that no executor runs before approval and that rejection does not call the brain chain.
- **SC-002**: Offline tests prove empty responses and brain failures preserve drafts and return clear messages.
- **SC-003**: A mocked brain chain receives exactly one approved task and returns one archived commander plan.
- **SC-004**: All touched Python files compile and the full unittest suite passes without real credentials.

## Assumptions

- The Decepticon commander is a repo-internal role powered by Telegram's existing brain chain; the external Decepticon runtime is not required for this slice.
- Existing Telegram owner approval and state validation remain authoritative.
- Live brain execution still depends on the repository's configured brain credentials; offline tests do not claim a live brain run.
