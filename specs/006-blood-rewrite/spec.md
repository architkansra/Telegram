# Feature Specification: Blood core rewrite

**Feature Branch**: `vibe/blood-rewrite-88dab2`

**Created**: 2026-12-30

**Status**: In progress

**Input**: User description: Recode the existing Telegram project using the installed `anomalyco/blood` skill and Blood language.

## User Scenarios & Testing

### User Story 1 - Owner commands are parsed safely (Priority: P1)

Telegram owner commands must produce typed Blood commands, while malformed input must remain unknown rather than triggering an action.

**Independent Test**: Parse valid and malformed command strings with `blood test --engine vm`.

### User Story 2 - Approval callbacks fail closed (Priority: P1)

Only explicit approve/reject callbacks may resolve a pending proposal; unknown, malformed, and clip callbacks must not enter the general approval resolver. Clip and campaign callbacks must use their separate strict paths.

**Independent Test**: Verify callback parsing and one-time approval queue resolution.

### User Story 3 - Credentials are redacted (Priority: P1)

Credential assignments must not expose token, key, secret, password, cookie, or authorization values in rendered output.

**Independent Test**: Redact quoted and unquoted assignments while preserving unrelated text.

### User Story 4 - Result handling retains retry safeguards (Priority: P1)

Execution results must classify as posted, failed, or draft, and quota/rate-limit failures must not be retried.

**Independent Test**: Run result classification and retry tests.

### User Story 5 - Pipeline rules are ported without live side effects (Priority: P1)

Scheduler, state counters, research ranking, QA gates, warmup limits, publishing decisions, content bank rules, manager classification, and campaign rules must be available as offline-tested Blood logic.

**Independent Test**: Run the pure Blood module tests with dummy data.

## Requirements

### Functional Requirements

- **FR-001**: Implement a pure-Blood Telegram command parser.
- **FR-002**: Implement proposal storage and one-time approval resolution.
- **FR-003**: Implement strict approval, clip, and campaign callback parsing and credential redaction.
- **FR-004**: Implement result classification and bounded retry decisions.
- **FR-005**: Preserve the existing Python implementation during this incremental rewrite.
- **FR-006**: Add no external Blood packages, FFI, callbacks, or persistent toolchain changes.
- **FR-007**: Port the pure scheduler, state, research, QA, warmup, publishing, content, manager, and campaign rules.
- **FR-008**: Do not claim network, AI, durable persistence, executor, clipping, or workflow parity until those adapters are implemented and verified.

## Success Criteria

### Measurable Outcomes

- **SC-001**: `blood check` and `blood lint` pass.
- **SC-002**: All current Blood tests pass with `blood test --engine vm` (32 tests).
- **SC-003**: The change is delivered through the existing focused draft pull request without merging PR #68.

## Assumptions

- The full Python-to-Blood migration is incremental; this feature records verified pure logic, not a claim of complete migration.
- Offline tests use dummy data and no real Telegram or publishing credentials.
- Cryptographic fingerprinting remains pending security review.
