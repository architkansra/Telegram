# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI Tools (And Where It Still Falls Short)

I used to spend three hours writing a REST API endpoint with proper validation, error handling, and tests. Last week I did it in 45 minutes. The difference wasn't skill—it was changing how I work with AI.

Here's the workflow that actually works for me, the tools I pay for, and the honest truth about where this breaks down.

## My Actual Setup

**Primary:** Cursor (Pro, $20/month) with Claude 3.5 Sonnet as the default model  
**Secondary:** GitHub Copilot in VS Code ($10/month) for inline completions  
**Occasional:** ChatGPT Plus ($20/month) for architecture discussions and debugging weird errors

Total: $50/month. My employer reimburses this, but I'd pay it personally—the ROI is obvious.

## The Workflow That Works

### 1. Spec First, Code Second

I stopped asking AI to "build me a user service." That produces garbage. Now I write a markdown spec file in the repo:

```markdown
# UserService Spec

## Endpoints
- POST /users - Create user (email, password, name)
- GET /users/:id - Get user by ID
- PATCH /users/:id - Update name/email
- DELETE /users/:id - Soft delete

## Validation
- Email: RFC 5322 regex, unique constraint
- Password: min 12 chars, 1 uppercase, 1 number, 1 symbol
- Name: 2-100 chars, no HTML tags

## Error Responses
- 400: Validation errors (field-level)
- 404: User not found
- 409: Email already exists
- 500: Database errors (logged, not exposed)

## Tests Required
- Happy path for each endpoint
- Validation edge cases
- Duplicate email
- Not found scenarios
- Auth middleware integration
```

Then I prompt: "Implement this spec in `src/services/user.service.ts` using our existing Prisma schema and Zod validation patterns. Follow the error handling in `src/utils/errors.ts`. Write tests in `src/services/user.service.test.ts` using Vitest."

Result: 80% complete on first pass. I fix the other 20%.

### 2. Use `@` References Relentlessly

Cursor's `@` symbol lets me reference files, folders, docs, and git history. My prompts look like:

> "Add rate limiting to the auth endpoints. Reference `@src/middleware/rateLimiter.ts` for the existing pattern and `@docs/architecture.md` for our middleware conventions."

This prevents the AI from inventing new patterns that don't match the codebase.

### 3. One File at a Time

I never ask for multiple files in one prompt. Separate prompts for:
- The service logic
- The controller/routes
- The validation schemas
- The tests
- The migration (if needed)

Each prompt builds on the previous output. If something goes wrong, I know exactly where.

### 4. Test-Driven AI Development

I write the test file first (or have AI write it from the spec), then ask for implementation that passes those tests. This forces the AI to match my exact interface expectations.

```bash
# My loop
npm test src/services/user.service.test.ts -- --watch
# Fix failures, rerun, repeat
```

### 5. The "Explain This" Sanity Check

Before committing AI-generated code, I highlight it and press `Cmd+L` → "Explain this code to me like I'm a senior dev reviewing a PR." If I can't understand the explanation in 30 seconds, I rewrite it myself.

## Concrete Time Savings

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| CRUD endpoint + tests | 2.5-3 hrs | 35-50 min | Spec writing takes 10 min |
| Database migration | 45 min | 12 min | AI handles Prisma syntax |
| Refactor legacy module | 4-6 hrs | 1.5-2 hrs | Still requires manual cleanup |
| Debug obscure TypeScript error | 30-60 min | 5-15 min | Paste error + context |
| Write documentation | 1-2 hrs | 20 min | AI drafts, I edit |

These are my actual measured times over the last 20 tasks. Your numbers will differ.

## Where It Still Fails Me

**The limitation:** AI cannot maintain architectural consistency across a large codebase without constant supervision.

I learned this the hard way. I asked Cursor to "add a new payment provider abstraction" across our billing module. It created beautiful code—clean interfaces, proper dependency injection, comprehensive tests. But it invented a new pattern that didn't match our existing provider pattern in `src/billing/providers/`. Two weeks later, another dev (me, tired) extended the wrong abstraction. We now have two competing patterns.

The fix: I now maintain an `ARCHITECTURE.md` file with explicit patterns, and I `@` reference it in every prompt that touches structure. But I still catch drift weekly.

**Other failures:**
- Complex regex (AI hallucinates edge cases)
- Performance optimization (suggests O(n²) solutions confidently)
- Security-sensitive code (I write auth/crypto myself)
- Legacy codebases without types (AI gets lost)

## The Meta-Skill: Prompting as Specification

The real productivity gain isn't "AI writes code." It's that I now write specifications instead of implementation details. The spec *is* the prompt. This forces clarity—I can't hand-wave requirements anymore.

My spec template (saved as a snippet):

```markdown
## Task: [One sentence]

## Context
- Files to reference: @file1.ts @file2.ts
- Patterns to follow: @docs/patterns.md#section
- Constraints: [performance, security, compatibility]

## Acceptance Criteria
- [ ] Specific measurable outcome
- [ ] Edge case handled
- [ ] Tests pass

## Out of Scope
- [ ] What I'm explicitly NOT doing
```

## What I'd Tell My Past Self

1. **Pay for the good models.** The difference between GPT-4o and Claude 3.5 Sonnet for code is real. Don't cheap out.
2. **Invest in context.** `@` references, spec files, architecture docs—this is where the leverage lives.
3. **Keep your hands on the keyboard.** If you go 20 minutes without typing, you're losing context.
4. **Review like it's a junior's PR.** Because effectively, it is.
5. **Track your actual time.** You'll optimize what you measure.

---

The tools will change. The models will improve
