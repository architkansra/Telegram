# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I've been writing production code for twelve years. Six months ago, I started treating AI as a pair programmer instead of a search engine. My throughput on routine tasks dropped from hours to minutes. But the gains aren't uniform, and pretending they are will burn you.

Here's what actually changed in my workflow, with numbers.

## The Setup That Worked

I use **Cursor** as my daily driver. It's VS Code forked with the model baked in. I pay $20/month for the Pro tier. I also keep **Claude 3.5 Sonnet** open in a browser tab for architecture discussions—the context window handles entire codebases better than the IDE integration does right now.

My `.cursorrules` file is 180 lines. It encodes my team's conventions: TypeScript strict mode, no `any`, React Query for server state, Zod for validation, specific error-handling patterns. The model stops hallucinating our internal APIs once it has that context.

## Where the Time Goes

**Before AI:** A typical CRUD feature—endpoint, validation, database migration, React form, error states, tests—took me 3-4 hours.

**Now:** 45-75 minutes.

The breakdown:
- **Scaffolding** (15 min → 2 min): I type `// POST /api/projects with Zod schema, Prisma model, React Query hook` and get 80% of the boilerplate.
- **Business logic** (90 min → 40 min): I write the hard parts. AI handles the plumbing—mapping DTOs, wiring React Query invalidation, typing the Prisma include.
- **Tests** (60 min → 15 min): I describe the happy path and two edge cases. It generates Vitest + Testing Library code that passes on first run about 70% of the time.
- **Review** (30 min → 15 min): I still read every line. The bugs are subtler now—wrong invalidation keys, missing null checks on optional relations.

## The Prompt Pattern That Sticks

I stopped asking "write me a function." I started writing **specs as comments**:

```typescript
// Feature: Project member invitation
// - POST /api/projects/:id/invite
// - Body: { email: string, role: 'viewer' | 'editor' | 'admin' }
// - Validation: email format, role enum, prevent self-invite
// - Auth: require project owner or admin
// - Side effect: send invitation email via Resend
// - Return: { invitationId, expiresAt }
// - Tests: happy path, invalid email, unauthorized, duplicate invite
```

Then I hit Tab. The model fills in the route handler, the service layer, the email template, the test file. I fix the 2-3 things it gets wrong—usually the Prisma `where` clause on the duplicate check and the React Query cache key format.

## The Hard Limit: Context Rot

Here's the trade-off nobody talks about: **AI makes you faster at writing code you don't understand.**

Last month I let it generate a WebSocket connection manager with exponential backoff, heartbeat, and automatic reconnection. It worked. Two weeks later, a race condition caused duplicate messages under load. I spent six hours debugging because I hadn't written the reconnection logic—I'd only verified it "looked right."

Now I enforce a rule: **if I can't explain the algorithm to a junior dev, I don't commit it.** I make the AI rewrite the tricky parts with comments explaining *why*, not just *what*. It adds 10 minutes per complex file. It saves hours later.

## What I Don't Use It For

- **Architecture decisions**: Choosing between event sourcing and CRUD, designing the database schema, picking the caching strategy. I use Claude for *discussion*, not decisions.
- **Performance-critical paths**: The hot loop in our PDF generator, the WebSocket message parser. AI writes O(n²) algorithms that pass tests and fail in production.
- **Security-sensitive code**: Auth token handling, encryption, rate limiting. I write these myself and use AI only for the test cases.

## The Metric That Matters

I track **time-to-first-review**—from opening a ticket to opening a PR. My six-month average dropped from 4.2 hours to 1.8 hours. But **defect rate in review** stayed flat at ~3 comments per PR.

The speedup is real. The quality didn't improve. That's the honest picture.

---

*If you try this: start with a `.cursorrules` file. Spend an hour documenting your stack's conventions. The first week will feel slower. Week two pays it back.*
