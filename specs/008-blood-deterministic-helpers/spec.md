# Feature Specification: Blood deterministic helpers batch

**Feature Branch**: `vibe/blood-helpers-1316f5`

**Created**: 2027-01-02

**Status**: In progress

**Input**: User description: "Port bounded deterministic helpers for distill, Decepticon commander task selection, and resume Markdown snapshot rendering without live side effects"

## User Scenarios & Testing

### User Story 1 - Deterministic helper parity (Priority: P1)

Port pure logic from `distill.py`, `decepticon_commander.py`, and `resume.py` into Blood modules while reusing existing redaction and fence helpers.

**Independent Test**: Run native offline Blood tests for the new modules.

## Requirements

- **FR-001**: Add `distill.blood` with bounded heuristic lessons and knowledge-block assembly.
- **FR-002**: Add `decepticon_commander.blood` with safe slug generation and redacted open-task selection.
- **FR-003**: Add `resume_render.blood` with bounded redacted Markdown snapshot rendering.
- **FR-004**: Reuse `redact_credentials` and `resume_fenced`; do not duplicate them.
- **FR-005**: Do not perform file I/O, LLM calls, Git subprocesses, network calls, or publishing.

## Success Criteria

- **SC-001**: `blood check` and `blood lint` pass.
- **SC-002**: Native offline Blood suite passes with the five new tests (203 total).
- **SC-003**: Existing Python suite remains 172/172 passing.
