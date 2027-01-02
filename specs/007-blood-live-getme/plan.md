# Implementation Plan: Controlled Blood live getMe workflow

**Branch**: `vibe/blood-rewrite-88dab2` | **Date**: 2027-01-02 | **Spec**: [spec.md](./spec.md)

## Summary

Add one manually dispatched GitHub Actions workflow that installs the pinned Blood toolchain and runs only the controlled Blood `getMe` entrypoint using the existing Actions secret.

## Technical Context

**Language/Version**: Blood 0.0.27, GitHub Actions YAML

**Primary Dependencies**: Blood 0.0.27 release binary, locked first-party Blood packages, Clang/LLD, OpenSSL development headers

**Storage**: N/A

**Testing**: Workflow dispatch plus log inspection; existing Blood and Python offline suites remain unchanged

**Target Platform**: GitHub-hosted `ubuntu-latest`

**Project Type**: CI workflow

**Constraints**: Token must remain write-only in GitHub Secrets and must never appear in logs, commits, or PR text

## Constitution Check

- Owner approval is required and has been given for controlled live getMe.
- Secrets remain only in GitHub Secrets.
- No publishing, deployment, merge, or full bot-cycle execution is included.

## Project Structure

```text
.github/workflows/blood-live-getme.yml
specs/007-blood-live-getme/
├── spec.md
├── plan.md
└── tasks.md
```

**Structure Decision**: Keep the workflow at repository root under `.github/workflows/` and keep its Spec Kit artifacts in a new focused spec directory.
