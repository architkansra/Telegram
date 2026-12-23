# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend 40% of my day writing boilerplate. Now it's closer to 15%. Here's the actual workflow that got me there, the tools I pay for, and the places where AI still wastes my time.

## The Baseline: What I Was Doing Before

Six months ago, a typical feature ticket looked like this:

1. Read the spec (15 min)
2. Set up the file structure, imports, types (20 min)
3. Write the happy path logic (45 min)
4. Handle edge cases and error states (30 min)
5. Write tests (35 min)
6. Debug the tests (20 min)
7. PR description and review fixes (25 min)

**Total: ~3 hours for a medium-complexity CRUD feature.**

The frustrating part? Steps 2, 4, and 5 were mostly mechanical. I knew the patterns. I'd written them hundreds of times. But I still had to type them.

## The Setup That Actually Works

I don't use one tool. I use three, each for a specific job:

### 1. Cursor (IDE) — $20/month
This replaced VS Code for me. The `Cmd+K` inline edit and `Cmd+L` chat are where 80% of my AI interaction happens. Key settings I changed:
- **Disable auto-complete** — it's too aggressive and breaks my flow
- **Enable "Apply to File" only on explicit accept** — prevents silent bugs
- **Custom instructions** in `.cursorrules`: "Prefer explicit types. No `any`. Use Zod for validation. Follow existing file patterns."

### 2. GitHub Copilot Chat — $10/month (included with Copilot)
Better for cross-file refactors and "explain this legacy code" questions. I keep it open in a side panel.

### 3. Claude 3.5 Sonnet (API) — ~$15/month via OpenRouter
For architecture decisions, complex algorithms, and "write me a complete module" tasks. I paste context, get a full file back, then review line by line.

**Total tool cost: ~$45/month.** My employer covers it, but I'd pay personally — it saves me ~40 hours/month.

## My Actual Workflow Now

Same feature ticket, new process:

### 1. Spec → Prompt (5 min)
I write a structured prompt in a scratchpad:

```
Build a POST /api/v1/subscriptions endpoint.
- Input: { planId: string, paymentMethodId: string, trialDays?: number }
- Auth: Bearer token, require 'billing:write' scope
- Validation: Zod schema, reject unknown keys
- DB: Prisma, create Subscription + PaymentMethod records in transaction
- Idempotency: Accept Idempotency-Key header, return existing if duplicate
- Events: Emit 'subscription.created' to Redis stream
- Tests: Vitest, 80% coverage minimum, mock Prisma and Redis
- Follow patterns in src/routes/billing.ts and src/services/stripe.ts
```

### 2. Generate Scaffold (3 min)
In Cursor: `Cmd+K` → paste prompt → accept. I get routes, services, types, and test files in ~30 seconds.

### 3. Review and Fix Types (8 min)
This is where I catch the hallucinations:
- AI invents Prisma methods that don't exist (`findUniqueOrThrow` → actually `findUnique` + manual throw)
- Missing imports for custom error classes
- Zod schemas that don't match the Prisma model exactly

### 4. Write the Tricky Logic Myself (15 min)
The idempotency key handling, the Redis stream payload shape, the transaction rollback edge case — I write these. AI gets the retry logic wrong 60% of the time.

### 5. Generate Tests, Then Curate (12 min)
`Cmd+K` in the test file: "Add tests for: duplicate idempotency key returns 409, invalid planId returns 400, missing auth returns 401, DB timeout returns 503."

I get 12 tests. I delete 4 that test implementation details. I add 3 the AI missed (concurrent requests with same idempotency key, partial transaction failure).

### 6. Run and Iterate (5 min)
`pnpm test` → fix 2-3 failures → done.

**New total: ~48 minutes.** That's 3.75x faster.

## Where AI Still Costs Me Time

**The honest trade-off: Debugging AI-generated code takes longer than debugging my own.**

When I write code, I have a mental model. When it breaks, I know where to look. When AI writes it, I have to *reconstruct* the model first.

Example: Last week, an AI-generated Prisma transaction had a subtle bug — it created the Subscription before validating the PaymentMethod belonged to the user. The test passed because the mock didn't enforce referential integrity. Production didn't.

Finding that took 45 minutes. Writing the correct version from scratch would've taken 10.

**Rule I follow now:** AI writes the *structure*, I write the *invariants*.

## Specific Patterns That Work Reliably

| Task | AI Success Rate | My Approach |
|------|-----------------|-------------|
| Zod schemas from TypeScript types | 95% | Accept, verify field names |
| CRUD route handlers | 90% | Generate, add auth/validation manually |
| Test boilerplate (describe/it/mock setup) | 95% | Generate, write assertions myself |
| Database migrations | 60% | Never trust — write by hand |
| Complex regex | 80% | Verify with test cases |
| Refactor across 5+ files | 40% | Do manually, use AI for single-file pieces |
| Architecture decisions | 30% | Use as sounding board, decide myself |

## The Metrics I Track

I added a simple script to my git hooks that logs:
- Files changed
- Lines added/removed
- Time from first commit to PR open (via timestamp in commit message)

Last 20 features:
- **Median time to PR: 52 minutes** (was 180)
- **Lines of my code per feature: ~180** (was ~450)
- **AI-generated lines accepted without edits: ~35%**
- **Bugs caught in review: unchanged** (AI doesn't reduce logic errors)

## What I'd Tell My Past Self

1. **Pay for the good models.** The difference between GPT-4o and Claude 3.5 Sonnet for code is real. Don't cheap out on $15/month.
2. **Build a prompt library.** I have 12
