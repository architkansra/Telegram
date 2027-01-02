# Developer productivity with AI

# Developer Productivity With AI: A Field Guide That Holds Up

I stopped treating AI coding tools as magic and started treating them like a fast, occasionally overconfident junior teammate: useful for momentum, dangerous for judgment. The productivity gain is real when the workflow is designed around verification. It is mostly theater when the workflow is “ask the model, paste the diff, hope.”

This is the setup I use to make AI useful without outsourcing my engineering brain.

## The uncomfortable premise

AI does not make you productive by writing code for you. It makes you productive by compressing the boring parts: scaffolding, translation, test outlines, doc drafts, regex, migrations, glue code, and the first pass at unfamiliar APIs. The judgment still belongs to you: what to build, what to reject, what to measure, and what to ship.

The biggest mistake I see is measuring “lines accepted.” That rewards volume, not value. A 600-line generated diff that passes review and survives staging is worth more than a 60-line snippet that looks clever and hides a subtle bug.

## What actually gets faster

These are the categories where AI tends to pay off reliably:

- **Boilerplate and scaffolding:** CRUD endpoints, DTOs, serializers, CLI flags, config files, Docker glue, CI steps.
- **Test generation:** first-pass unit tests, edge-case enumeration, property-based test ideas, fixture factories.
- **Codebase orientation:** “Explain this module,” “where is authentication enforced?”, “trace this request from controller to database.”
- **Migrations:** framework upgrades, API renames, dependency replacements, config schema changes.
- **Documentation:** README drafts, runbooks, ADRs, changelog summaries, onboarding notes.
- **Debugging assistance:** hypothesis lists, log interpretation, “what could cause this stack trace?”
- **Review prep:** “find risky parts of this diff,” “suggest missing tests,” “list assumptions this code makes.”

These are not glamorous. That is the point. AI is excellent at reducing activation energy.

## What does not get magically faster

AI is weaker where the problem is ambiguous, political, or deeply contextual: architecture under constraints, product trade-offs, performance under real traffic, security boundaries, data modeling for future change, and anything requiring knowledge of why the system became weird.

If the task begins with “it depends,” the model will still answer confidently. That confidence is not evidence.

## A concrete workflow that works

Here is the loop I use for AI-assisted implementation.

### 1. Write the task in engineering terms, not vibes

Bad prompt:

> Build user settings page.

Better prompt:

> Add a settings page for notification preferences. Stack: React, TypeScript, existing design system in `components/ui`, API client in `lib/api.ts`. Requirements: email digest toggle, product update toggle, save button disabled while pending, optimistic update with rollback on error, accessible labels, tests for save success and failure. Do not invent new dependencies. Follow patterns in `features/profile`.

The quality of the output is mostly determined by the quality of constraints.

### 2. Ask for a plan before code

I want the model to expose its assumptions before it generates a diff. Ask for:

- files it expects to touch
- data flow
- edge cases
- test strategy
- risks and unknowns
- questions it cannot answer from the repo

If the plan is wrong,
