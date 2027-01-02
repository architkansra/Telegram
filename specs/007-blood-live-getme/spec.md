# Feature Specification: Controlled Blood live getMe workflow

**Feature Branch**: `vibe/blood-rewrite-88dab2`

**Created**: 2027-01-02

**Status**: In progress

**Input**: User description: "Run controlled Blood live getMe using the existing GitHub Actions secret without exposing the token"

## User Scenarios & Testing

### User Story 1 - Controlled getMe (Priority: P1)

Run only the Blood `telegram_live.main` getMe entrypoint from a dedicated manually dispatched GitHub Actions workflow.

**Why this priority**: This verifies the real Blood HTTPS/TLS adapter without running the full bot cycle or publishing anything.

**Independent Test**: Dispatch `blood-live-getme.yml` and confirm a successful getMe result with no token in logs.

**Acceptance Scenarios**:

1. **Given** `TELEGRAM_BOT_TOKEN` exists in GitHub Actions secrets, **When** the workflow runs, **Then** getMe succeeds and the token is not printed.
2. **Given** the token is missing, **When** the workflow runs, **Then** it fails closed before any request.

## Requirements

### Functional Requirements

- **FR-001**: Add a dedicated `workflow_dispatch` workflow; do not dispatch the full bot workflows.
- **FR-002**: Pass `TELEGRAM_BOT_TOKEN` only through `${{ secrets.TELEGRAM_BOT_TOKEN }}` into the Blood process environment.
- **FR-003**: Install the pinned Blood 0.0.27 toolchain and fetch the locked packages before running.
- **FR-004**: Run only `blood run telegram_live.main` from the `blood/` directory.
- **FR-005**: Do not print, log, commit, or otherwise expose the token value.

## Success Criteria

### Measurable Outcomes

- **SC-001**: The dedicated workflow completes getMe successfully with exit code 0.
- **SC-002**: No workflow log contains the token value.
- **SC-003**: No publishing, message sending, deployment, or merge step runs.

## Assumptions

- `TELEGRAM_BOT_TOKEN` already exists in repository Actions secrets.
- GitHub-hosted runners can download the Blood release and fetch locked packages from GitHub.
