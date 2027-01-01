# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Fails Me)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and TypeScript types. Last week I did it in 45 minutes. The difference wasn't skill—it was changing *where* I apply AI in my workflow.

Here's the system that actually works for me, the tools I pay for, and the places I've learned to stop trusting the output.

## My Actual Workflow

### 1. Specification First, Code Second

I stopped asking AI to "build me a feature." Instead, I write a spec document first—usually 200-300 words in a markdown file describing inputs, outputs, edge cases, and error states. Then I feed that spec to the model.

```
## Spec: User Export Endpoint
- GET /api/v1/users/export?format=csv|json&status=active|pending
- Returns streamed response (memory efficient)
- Includes: id, email, created_at, last_login, status
- Filters: status (optional), date_range (optional)
- Rate limit: 5 req/min per user
- Auth: requires admin role
```

This prevents the "vibe coding" trap where the AI makes reasonable-looking but wrong assumptions about your business logic.

### 2. One File at a Time

I never ask for multiple files in one prompt. Single-file context keeps the model focused and makes review manageable. My typical prompt pattern:

> "Here's the spec [paste spec]. Here's the existing route file [paste file]. Add the export endpoint following the existing patterns in this file. Use the `csv-stringify` package already in package.json. Return only the modified file."

### 3. The Review Checklist

Every AI-generated diff gets reviewed against this checklist before I commit:

- [ ] Types match the database schema (I keep `schema.prisma` open in a split pane)
- [ ] Error handling follows our `AppError` class pattern
- [ ] No `any` types introduced
- [ ] Logging uses our structured logger, not `console.log`
- [ ] Tests would pass (I run the related test file immediately)

This takes 3-5 minutes per file but catches 90% of the subtle bugs.

## Tools I Actually Pay For

| Tool | Monthly Cost | What I Use It For |
|------|--------------|-------------------|
| GitHub Copilot | $10 | Inline completions, test generation |
| Claude Pro | $20 | Complex refactoring, architecture questions, spec-to-code |
| Cursor | $20 | Multi-file edits, codebase chat, debugging |

I tried the free tiers. The context limits and slower models cost me more in review time than the subscriptions cost.

## Concrete Time Savings (My Last Sprint)

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| CRUD endpoint + tests | 2.5 hrs | 35 min | Spec writing takes 10 min |
| Database migration + rollback | 45 min | 12 min | AI writes SQL, I verify |
| React form with validation | 3 hrs | 55 min | Zod schema + React Hook Form |
| Legacy code explanation | 1 hr | 15 min | Paste 200 lines, ask "what does this do?" |
| **Total** | **~7.25 hrs** | **~1.9 hrs** | **74% reduction** |

These are real numbers from my time tracker (Toggl), not estimates.

## Where It Still Fails Me

**AI cannot design your domain model.**

I learned this the hard way on a billing system. I asked Claude to "design the subscription schema" and got a normalized structure that looked correct but couldn't handle our actual requirements: proration on plan changes, grace periods, usage-based overages, and trial extensions—all interacting.

The model doesn't know your business edge cases. It knows patterns. I spent two days untangling that schema. Now I design the domain myself (paper, whiteboard, or Excalidraw), then ask AI to implement the tables and migrations.

**Second failure: debugging production issues.** AI can suggest causes, but it doesn't have your logs, your infrastructure, or your deployment history. I still spend the same time on `kubectl logs` and Datadog traces.

## The Habit That Changed Everything

I created a `prompts/` folder in my project root with reusable prompt templates:

```
prompts/
├── new-endpoint.md
├── new-react-component.md
├── database-migration.md
├── unit-tests.md
└── refactor-service.md
```

Each template has placeholders for spec, existing code, and conventions. I fill them in, copy to the AI, get consistent results. No more rewriting the same context every time.

## One Trade-off You Should Know

**You lose the "muscle memory" of writing boilerplate.**

After six months of this workflow, I caught myself unable to write a basic Express middleware from scratch without Copilot. I now schedule one "no-AI Friday" per month—build something small entirely manually. Keeps the fundamentals sharp.

---

The productivity gain is real. But it comes from treating AI as a *compiler for intent* rather than a *generator of code*. Write the intent clearly. Review the output rigorously. Keep the domain knowledge in your head.
