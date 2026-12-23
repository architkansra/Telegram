# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I resisted AI agents for six months. The demos looked impressive—autonomous loops, tool use, memory—but every time I tried to plug one into a real client project, it hallucinated API endpoints, invented database schemas, or confidently deleted the wrong branch.

Then I stopped treating agents like junior developers and started treating them like power tools: dangerous if you don't respect the kickback, transformative if you clamp the workpiece down first.

Here's the system that actually works for me.

## The Split That Changed Everything

I divide every project into two tracks:

**Track A — Agent territory:** Repetitive, well-scoped, high-volume tasks with clear success criteria.  
**Track B — My territory:** Architecture decisions, client communication, ambiguous requirements, anything where "good enough" isn't good enough.

Right now, agents handle roughly 40% of my billable hours. Not because I'm lazy—because the math works. A $150/hour client doesn't want to pay me to write boilerplate GraphQL resolvers or migrate 200 CSS class names to Tailwind. They want to pay me for the 20% of decisions that determine whether the project succeeds.

## My Agent Stack (What I Actually Pay For)

| Tool | Monthly Cost | What It Does For Me |
|------|--------------|---------------------|
| **Cursor** (Pro) | $20 | In-editor agent for refactoring, test generation, documentation |
| **Claude Code** (via API) | ~$80-120 usage | Multi-file refactors, legacy code archaeology, migration scripts |
| **GitHub Copilot** | $19 | Inline completions, commit messages, PR descriptions |
| **Zapier + OpenAI API** | ~$30 | Client intake forms → structured briefs → Notion tickets |

Total: ~$150-170/month. One mid-sized project covers it for the year.

## Concrete Workflows That Survive Contact With Reality

### 1. Legacy Codebase Onboarding (Saves 3-4 hours/project)

New client hands me a 50k-line Rails app with zero tests and three developers' worth of conflicting patterns. Old way: I'd spend a day reading models, controllers, and `db/schema.rb` taking notes.

New way:
```bash
# In Cursor terminal
claude-code "Analyze this codebase and generate a MARKDOWN map covering:
- All models with associations and key methods
- Service objects and their public interfaces
- Background job hierarchy
- Database indices missing on foreign keys
- Security concerns (mass assignment, SQL injection vectors)
Output to CODEBASE_MAP.md"
```

The agent produces a 200-line map in 90 seconds. I verify 10% of it manually, correct the hallucinations (usually 2-3 per run), and have a reference document I update across the engagement. Client gets a "codebase audit" deliverable they didn't ask for but love.

### 2. Migration Scripts That Don't Break Production

Converting a `User` model from single-table inheritance to a `Profile` polymorphic association across 2M records. Zero-downtime requirement.

I write the *specification*:
```markdown
## Migration Spec: User → Profile Polymorphic

**Constraints:**
- Zero downtime (read/write during migration)
- Reversible within 5 minutes
- No data loss
- Must handle 2M records in < 4 hours

**Current state:**
- users table: id, type (Admin/Customer/Partner), email, encrypted_password, 40 other columns
- No existing profiles table

**Required steps:**
1. Create profiles table with polymorphic indexes
2. Backfill in batches of 5,000 with advisory locks
3. Add triggers for dual-write during cutover
4. Switch reads to profiles
5. Drop users.type column
```

Then: `claude-code "Generate Rails migration + backfill script + trigger functions + rollback plan per spec above. Use `disable_ddl_transaction!` where needed. Output separate files."`

I review every line. The agent catches the `disable_ddl_transaction!` requirement I'd forget. I catch the missing `WHERE type IS NOT NULL` on the backfill that would crash on legacy null records. We ship Friday 10 PM, rollback tested, zero incidents.

### 3. Test Suite Generation for Untested Code

Client has a critical payment service with 0% coverage. I need 80%+ before I touch the Stripe integration.

```bash
claude-code "Read app/services/payment_processor.rb and generate RSpec tests covering:
- Successful charge with idempotency key
- Insufficient funds decline
- Card expired decline
- Network timeout retry (3x with exponential backoff)
- Webhook signature verification
- Idempotency key reuse returns original charge
Use VCR cassettes for external requests. Mock Stripe::Customer.create.
Output to spec/services/payment_processor_spec.rb"
```

First run: 147 tests, 12 failures. Most are fixture issues (wrong factory traits, missing `create(:customer)`). I fix fixtures, re-run agent on just the failing tests: "These 12 tests fail with [error]. Fix the test setup, not the implementation." Second run: 147 passing. Coverage: 83%.

Time invested: 45 minutes vs. 4-6 hours manual.

### 4. Client Intake → Structured Brief (Saves 1 hour/project)

Typeform webhook → Zapier → OpenAI API (structured output) → Notion database.

Prompt:
```json
{
  "role": "system",
  "content": "Extract structured project brief from client intake form. Output JSON only."
}
{
  "role": "user",
  "content": "Form response: {{form_data}}"
}
```

Schema enforces: `project_type`, `tech_stack[]`, `timeline_weeks`, `budget_range`, `decision_makers[]`, `existing_repo`, `must_have_features[]`, `nice_to_have_features[]`, `red_flags[]`.

I review the Notion card before the discovery call. Red flags auto-highlighted: "no technical co-founder," "fixed scope + fixed timeline + fixed budget," "we need it by [date] but haven't designed it yet." Walk in prepared or walk away.

## The Guardrails That Prevent Disasters

**1. Never let an agent write to production without my explicit commit.**  
Agents work in feature branches. I review diffs. I run the test suite. I merge. No exceptions.

**2. Every agent session starts with a written spec.**  
If I can't write the spec in 5 minutes, the task isn
