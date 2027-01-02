# Developer productivity with AI

# Developer Productivity with AI: A Practical Playbook for Shipping Better Code Faster

I used to think AI coding tools were either a magic wand or a gimmick. After using them across side projects, production services, and messy legacy repositories, my honest take is simpler: AI is a force multiplier for developers who already know how to think, and a confusion amplifier for developers who outsource thinking.

The useful framing is not “AI replaces programmers.” It is “AI changes where developer time goes.” Less typing. More specification, review, testing, integration, and judgment. That trade can be very good if you set the workflow up deliberately.

## Where AI Actually Helps

The biggest wins are not in heroic greenfield architecture. They are in the boring middle of software work: turning vague intent into a first draft, explaining unfamiliar code, generating tests, and reducing context-switching.

In my workflow, AI is strongest at five jobs:

1. **Boilerplate and scaffolding**: CRUD handlers, DTOs, migration skeletons, CLI flags, config parsing, basic React components, Terraform modules.
2. **Codebase explanation**: “Explain this module, its entry points, data flow, and failure modes.” This saves hours when inheriting a service.
3. **Test generation**: Unit tests around pure functions, edge cases I forgot, table-driven tests, and characterization tests before refactoring.
4. **Mechanical refactors**: Rename across files, convert callback style to async/await, migrate an API client, normalize error handling.
5. **Documentation drafts**: README sections, runbooks, ADRs, changelog entries, onboarding notes.

The pattern is consistent: AI performs well when the task is local, the context is available, and success is easy to verify. It performs poorly when the task depends on unstated business intent, hidden production constraints, or taste that only comes from operating the system.

## Where It Wastes Time

AI is not a good substitute for deciding what should exist. I avoid handing it open-ended prompts like “build me a scalable platform.” That produces impressive-looking output with weak judgment.

I also do not let it own:

- Security-sensitive authorization logic without human review
- Database migrations with irreversible data changes
- Concurrency code I cannot test deterministically
- Performance-critical paths without profiling
- Compliance, privacy, or legal decisions
- Architecture choices that depend on team skill and operational maturity

A useful rule: if the cost of being subtly wrong is high, AI can propose, but it cannot approve.

## The Setup That Matters More Than the Model

People obsess over which assistant is best. The bigger lever is context quality. A mediocre model with excellent context often beats a strong model staring at a blank prompt.

My baseline setup:

- **Repository instructions**: a `CONTRIBUTING.md` or tool-specific rules file describing architecture, naming, testing, logging, error handling, and “do not touch” areas.
- **A short system brief**: language version, framework, package manager, test command, lint command, style constraints, and forbidden patterns.
- **Small tasks**: one function, one endpoint, one migration, one test file at a time.
- **Verification commands ready**: `npm test`, `pytest -q`, `go test ./...`, `cargo test`, `make lint`, or equivalent.
- **A review checklist**: correctness, security, observability, rollback, tests, and maintainability.

Example prompt I use constantly:

> You are working in a TypeScript service using Fastify, Prisma, and PostgreSQL. Follow the existing error-handling pattern in `src/http/errors.ts`. Implement `POST /v1/invoices/:id/void`. Requirements: only draft invoices can be voided; write an audit event; return 409 for invalid state; add unit tests for success, not-found, forbidden, and invalid-state cases. Do not change unrelated files. Show the diff plan before editing.

That prompt works because it names the stack, the constraints, the edge cases, and the acceptance criteria. Compare it with “add void invoice endpoint,” which invites the tool to invent product rules.

## A Repeatable Workflow

This is the loop I recommend:

1. **Write the acceptance criteria first**. Three to seven bullets. If you cannot state done, the model cannot infer it.
2. **Ask for a plan, not code**
