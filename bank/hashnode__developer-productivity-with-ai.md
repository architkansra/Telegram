# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend three hours writing a REST API with proper validation, error handling, and tests. Last week I built the same thing in 90 minutes. The difference wasn't skill—it was changing where I spend my mental energy.

## The Shift That Changed Everything

Six months ago I treated AI like a search engine: "how do I write a middleware in Express?" Now I treat it like a junior developer who types fast but needs architecture guidance.

**My current workflow for a new feature:**

1. **Write the interface first** — I define the function signatures, types, and expected behavior in a comment block
2. **Feed context, not prompts** — I paste the relevant existing files (models, utils, config) so the AI understands my patterns
3. **Review like a PR** — I read every line, run tests, then iterate

## Concrete Example: Authentication Middleware

Here's what I actually pasted into Cursor last week:

```typescript
// Context: Express + TypeScript + Prisma
// Existing patterns: see src/middleware/rateLimiter.ts, src/utils/errors.ts
// Need: JWT validation, role checking, attach user to request
// Error format: { code: string, message: string, status: number }
```

The AI generated 80 lines. I deleted 12, rewrote 8, added 3 integration tests. Total time: 22 minutes. Manual would've been 90.

## Tools I Actually Pay For

| Tool | Monthly Cost | What It Replaces |
|------|-------------|------------------|
| Cursor Pro | $20 | VS Code + Copilot + separate chat |
| GitHub Copilot | $10 | Stack Overflow tabs |
| Warp Terminal | Free | Remembering jq syntax |

I cancelled my ChatGPT Plus subscription. The IDE integration matters more than chat quality.

## The Metrics I Track

- **First-pass compile rate**: 73% (was 45% with raw Copilot)
- **Test coverage on AI-generated code**: 91% (I write the tests)
- **Time to working prototype**: 40% of baseline

## The Honest Trade-off

**I'm losing deep framework knowledge.**

When the AI generates a Prisma query with a complex `include` clause, I accept it if tests pass. Six months later I debug a performance issue and realize I don't know how that query translates to SQL. I've started forcing myself to read the generated SQL once a week—`npx prisma migrate diff --from-empty --to-schema-datamodel`—but it's a discipline problem, not a tool problem.

## What I Won't Delegate

- Database schema design (migration rollbacks are painful)
- Security-sensitive code (auth, encryption, payment flows)
- Architecture decisions (service boundaries, event schemas)
- Code reviews for teammates

## Starting Template

Save this as `.cursorrules` in your project root:

```
You are a senior TypeScript developer.
Follow the patterns in /src exactly.
Prefer explicit types over inference.
Write tests in the same file using Vitest.
Return only the file content, no explanations.
```

## The Bottom Line

AI doesn't make you a better architect. It makes you a faster implementer. The leverage comes from spending the saved time on the things AI can't do: talking to stakeholders, designing boundaries, and fixing the weird bug that only happens in production on Tuesdays.

---

*What's your actual time savings? Drop your numbers in the comments—I'm collecting data.*
