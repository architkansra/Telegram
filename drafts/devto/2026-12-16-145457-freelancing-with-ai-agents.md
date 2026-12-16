# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I used to think AI would replace freelancers. Then I started treating it like a junior developer who never sleeps, never complains, and occasionally hallucinates a library that doesn't exist.

Six months into this experiment, AI agents handle roughly 40% of my billable hours. Not the creative work — the scaffolding, the boilerplate, the repetitive refactoring, the test coverage gaps I've been ignoring for years.

Here's the system that actually works.

## The Stack That Stuck

After burning through a dozen "AI coding assistants," I settled on three tools that earn their keep:

**Claude Code** (via the CLI) for repository-level tasks. It reads the whole codebase, understands the patterns, and makes consistent changes across 20+ files. I use it for: adding feature flags across the codebase, migrating from class components to hooks, updating TypeScript interfaces when the backend schema changes.

**Cursor** for inline editing. The tab completion is genuinely faster than typing when I know exactly what I want. The `@codebase` context means I can ask "where do we handle Stripe webhooks?" and get the right file instantly.

**Aider** for git-native workflows. It commits after every change. When it breaks something (and it will), I `git reset --hard` and try a different prompt. No cleanup needed.

Total monthly cost: ~$120 across all three. My rate covers that in the first hour.

## The Workflow That Keeps Clients Happy

### 1. Spec First, Code Second

I never send a vague prompt to an agent. I write a `SPEC.md` first — usually 50-200 lines covering:

- Exact file paths to modify
- Function signatures with types
- Edge cases the agent will miss (null handling, race conditions, rate limits)
- Test cases that must pass
- What *not* to touch

Example from a recent Stripe migration:

```markdown
## SPEC: Migrate from Stripe Checkout Sessions to Payment Intents

### Files to modify
- src/payments/stripe.ts — replace createCheckoutSession with createPaymentIntent
- src/hooks/usePayment.ts — update return type, add confirmPaymentIntent
- src/components/PaymentForm.tsx — swap Elements for PaymentElement

### Constraints
- Do NOT touch src/payments/webhooks.ts — separate PR
- Keep backward compatibility for 30 days via feature flag `use_payment_intents`
- Idempotency keys must use `payment_intent_${orderId}` format

### Tests required
- PaymentIntent creation succeeds with valid amount/currency
- Confirmation fails gracefully on declined card (test card 4000000000000002)
- Webhook handling unchanged — verify in integration test suite
```

The agent gets this spec + the relevant files. I review the diff. If it's clean, I commit. If not, I refine the spec and re-run.

### 2. The "Trust But Verify" Loop

Agents write plausible-looking bugs. My verification checklist:

- **TypeScript compiles** — `npm run typecheck` catches 60% of hallucinations
- **Unit tests pass** — I write the tests *before* the agent touches code
- **Integration tests hit staging** — Real Stripe test keys, real database
- **Manual smoke test** — I click through the happy path myself

The agent writes the implementation. I write the tests. This division of labor is the only thing that keeps quality high.

### 3. Context Management Is the Real Skill

Agents fail when context exceeds their window. My rules:

- **One task per session** — Don't ask for auth refactor *and* dashboard redesign
- **Feed only relevant files** — Use `@file` references, not `@codebase` for everything
- **Reset between tasks** — Fresh session = fresh context = fewer hallucinations
- **Commit working state** — If the agent gets stuck, I have a clean baseline

I've learned to recognize the "confidence collapse" — when the agent starts apologizing and contradicting itself. That's my signal to stop, reset, and break the task down smaller.

## Where This Falls Apart

**The honest limitation: agents cannot make product decisions.**

They don't know your client's business. They don't know which technical debt is strategic vs. accidental. They'll happily "optimize" a query that runs once a month while ignoring the N+1 that kills the dashboard every morning.

I had an agent refactor an entire authentication flow to use JWTs with refresh tokens — clean code, great tests, zero vulnerabilities. The client needed session-based auth for their legacy iframe embed. Three days wasted because I didn't constrain the spec enough.

Now every spec includes a "Product Context" section:

```markdown
### Product Context
- Client's marketing site embeds our dashboard via iframe (same-origin)
- Session cookies required — no localStorage access in Safari iframe
- Migration to JWT planned for Q3 but not approved yet
- DO NOT introduce breaking changes to auth flow
```

## The Economics

| Task Type | Time Before | Time With Agent | Quality Delta |
|-----------|-------------|-----------------|---------------|
| CRUD endpoints | 2-3 hrs | 45 min | Same (I write tests) |
| Test coverage gaps | 4+ hrs | 1.5 hrs | Better (agent finds edge cases I miss) |
| TypeScript migrations | 6-8 hrs | 2-3 hrs | Same (strict mode catches errors) |
| New feature design | N/A | N/A | **I still do this** |
| Client communication | N/A | N/A | **I still do this** |
| Architecture decisions | N/A | N/A | **I still do this** |

The 40% figure comes from tracking my Toggl entries for three months. Your percentage will vary based on codebase maturity, test coverage, and how much of your work is genuinely novel vs. pattern repetition.

## What I Don't Automate

- **Client calls** — The relationship *is* the product
- **Architecture reviews** — Trade-offs require business context
- **Pricing conversations** — Agents don't know your rent
- **Hiring/firing subcontractors** — Judgment calls
- **Debugging production incidents at 2am** — I want a human who understands the blast radius

## Getting Started This Week

If you want to try this without risking client work:

1. **Pick a side project** with real complexity — auth, payments, background jobs
2. **Write one SPEC.md** for a feature you've been avoiding
3. **Run the agent** — expect 3-4 iterations before the diff is clean
4. **Measure** — time yourself vs. your estimate
5. **Dec

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)