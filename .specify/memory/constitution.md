# Telegram Earning Bot Constitution

## Core Principles

### I. Root-Cause and Minimal Change

Every fix MUST start with a concrete log, test, or reproduction of the failure. Changes MUST be the smallest correct change, follow existing repository patterns, and rerun the failing check after the fix. Unrelated user work MUST be preserved.

### II. Owner Approval and Fail-Closed Publishing

Every work that requires approval MUST retain its owner-controlled Yes/No gate. The bot MUST NOT auto-approve, publish, or trigger a real post without the required approval. Missing keys MUST produce a clear Hinglish message and preserve a draft archive. State synchronization MUST remain fail-closed and MUST NOT overwrite remote changes or bypass validation.

### III. Security and State Integrity

Secrets MUST remain only in GitHub Secrets or gitignored local configuration. Cookies, tokens, API keys, private keys, and credential values MUST NOT appear in code, state, tests, commits, or pull requests. State files MUST remain valid, and test-generated state changes MUST be restored before staging.

### IV. Verification and Reviewable Delivery

Touched Python files MUST pass compilation, and offline smoke or unit tests MUST run without real credentials. Relevant regression tests and the full suite MUST pass before delivery. Changes MUST be reviewable through a focused branch and pull request; merging MUST require explicit user approval.

### V. Simplicity and Compatibility

New work MUST reuse the existing agents, executors, state stores, and test conventions. Dependencies MUST NOT be added unless the repository already uses them or guidance requires them. Scheduled execution MUST remain short, bounded, and ToS-safe, with no unnecessary keep-alive or public exposure.

### VI. Spec Kit Mandatory Workflow

Every coding task MUST use the installed Spec Kit skills for specification, planning, ordered tasks, implementation, and convergence. A small fix MUST still record a lightweight specification and tasks before implementation; skipping Spec Kit entirely requires an explicit user exception. Ambiguous or high-risk work MUST also use the appropriate clarification, checklist, or analysis skill. The constitution and `AGENTS.md` rules MUST be applied during planning and review.

### VII. Cross-Sandbox Resume

Every new sandbox MUST use `RESTORE.md` as its single entrypoint and run `python3 resume.py` before acting. The scanner MUST refresh the snapshot with `--write` at session end or after resume-relevant changes, and the snapshot MUST be committed when those changes are delivered. A repository MUST NOT be described as automatically starting a sandbox; explicit entrypoint invocation is required. Automatic merge, push, approval, and publishing remain prohibited.

## Repository-Specific Guardrails

New works MUST be registered through `works.py` and their executor path. State conflict handling MUST use the validated `state_guard.py` flow rather than historical overwrite or conflict-scrubbing shortcuts. Offline verification MUST NOT dispatch real publishing workflows or claim a live Instagram or YouTube post without evidence.

## Development Workflow

Each session MUST inspect `CHECKPOINT.md`, `state/state.json`, git status, and recent commits before acting. Work MUST use focused `vibe/` branches, exact-path staging, and reviewable commits. Verification MUST include `python3 -m py_compile` for touched files and `python3 -m unittest discover -s tests` when the suite is relevant.

## Governance

Amendments MUST have user approval, a documented rationale, and semantic-version updates. Pull requests MUST review compliance with these principles and `AGENTS.md`; this constitution guides Spec Kit planning and MUST NOT weaken the repository rulebook or explicit safety instructions.

**Version**: 1.2.0 | **Ratified**: 2026-12-25 | **Last Amended**: 2026-12-25
