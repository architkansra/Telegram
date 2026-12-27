# Feature Specification: Campaign state sync and poster isolation

**Feature Branch**: `vibe/state-sync-self-fix-4b469f`

**Created**: 2026-12-27

**Status**: Ready for review

**Input**: User description: State sync repeatedly fails on campaign conflicts, approvals do not persist, and poster creates duplicate Decepticon commander proposals.

## User Scenarios & Testing

### User Story 1 - Campaign conflict resolves safely (Priority: P1)

When two workflows update different campaign windows, state sync must choose the newer/active campaign instead of failing repeatedly.

**Independent Test**: Merge local and remote campaign dictionaries with different `until` values and verify the newer campaign wins.

### User Story 2 - Ambiguous campaign conflict remains fail-closed (Priority: P1)

When both sides have the same `until` but different topics, state sync must refuse instead of guessing.

**Independent Test**: Verify equal-window conflicting campaigns raise `ValueError`.

### User Story 3 - Poster does not create commander proposals (Priority: P1)

Poster must tick only posting works and must not create duplicate Decepticon commander proposals.

**Independent Test**: Verify commander-kind agents are excluded from poster agent selection while regular works remain.

## Requirements

### Functional Requirements

- **FR-001**: Campaign merge MUST choose the campaign with the greater numeric `until` value when topics differ.
- **FR-002**: Campaign merge MUST combine `used_by` only when topics are identical.
- **FR-003**: Equal-`until` conflicting campaign topics MUST raise `ValueError` and require manual resolution.
- **FR-004**: Poster MUST exclude agents whose work kind is `commander` from registration and ticking.
- **FR-005**: State validation and fail-closed behavior for invalid JSON, JSONL, conflict markers, and unrelated scalar conflicts MUST remain unchanged.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Offline tests prove newer campaign selection and same-topic `used_by` merging.
- **SC-002**: Offline tests prove ambiguous campaign conflicts still fail closed.
- **SC-003**: Offline tests prove poster excludes commander agents and retains regular works.
- **SC-004**: The full unittest suite passes without real credentials or network access.

## Assumptions

- `until` is a numeric timestamp; missing or invalid values are treated as zero for comparison.
- No automatic merge, checkout-theirs, ours, scrub, or base64 conflict workaround is introduced.
