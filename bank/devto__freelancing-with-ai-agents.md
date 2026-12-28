# Freelancing with AI agents

# How I Ship Freelance Projects 4x Faster Using AI Agents (Without Losing Clients)

I've been freelancing full-stack web work for about six years. About eighteen months ago I started letting AI agents handle the repetitive mechanical parts of my workflow, and my throughput roughly quadrupled. That sounds like marketing copy, but I have invoices to back it up. Here's what actually changed.

## The Setup: What "AI Agent" Means in My Workflow

I'm not talking about chatting with a chatbot. I mean agents that can execute multi-step tasks against my codebase: read files, write files, run tests, hit APIs, iterate. Tools like Claude Code, Cursor's agent mode, and Aider fall into this category. The distinction matters because the productivity gain comes from *autonomous execution with verification*, not from getting suggestions I still have to copy-paste.

My stack: Next.js (App Router), TypeScript, Prisma, PostgreSQL, deployed on Vercel. Most projects are either SaaS dashboards or marketing sites with a CMS backend. I bill hourly at $95/hr, mostly through a mix of direct clients and two agencies that subcontract to me.

## Where the 4x Actually Comes From

Let me break down a typical 40-hour project before and after.

**Before (March-ish of my transition):** A dashboard with auth, CRUD for 4 resources, a chart page, and a settings page. ~38-42 hours. Roughly: 6 hours scaffolding, 12 hours CRUD, 8 hours UI polish, 6 hours auth/integration, 4 hours bugs, 2 hours deploy.

**After:** Same scope, 9-11 hours. Here's where time went:

- Scaffolding: 20 min. Agent generates the Next.js structure, Prisma schema from my spec, migration, seed file. I review.
- CRUD: ~2 hours. I write one resource by hand as the pattern, then prompt the agent: "Replicate the pattern in /app/api/users for /products, /orders, /invoices. Keep validation zod. Match error shapes." It does it. I review diffs.
- UI polish: 4 hours. This is where I still spend real time because taste can't be delegated.
- Auth/integration: 1 hour. Clerk setup is mostly config now; agent wires env vars and middleware.
- Bugs: 1.5 hours. Fewer bugs overall, but the ones that exist are weirder.
- Deploy: 30 min.

So the win isn't "AI writes code." It's that the 60% of work that was mechanical (scaffolding, replication, boilerplate) collapses, and I spend my hours on the 40% that requires judgment.

## The Workflow That Keeps Quality High

The trap is moving fast and breaking things for clients who are paying for reliability. Three practices kept my bug rate flat or lower:

**1. Spec first, code second.** I write a 200-400 word spec in markdown before touching the agent. Endpoints, data shapes, edge cases. "User can archive an order only if status is 'draft'." The agent gets this as context. Vague prompts produce vague code.

**2. One agent, one task.** I don't ask it to "build the settings page." I ask: "Add a PATCH /api/settings endpoint that accepts {theme, notifications, language}, validates with zod, persists via prisma.settings.update, returns the updated row." Then separately: "Build the form in /app/settings/page.tsx consuming that endpoint, with loading and error states." Smaller scope = reviewable diffs.

**3. Tests before merge.** I have the agent write Playwright e2e tests for the happy path and one failure path per feature. If tests pass and I can read the diff in under 3 minutes, I merge. If the diff is longer than ~300 lines, I split the task.

**Tooling specifics:** Claude Code for terminal-driven work, Cursor for in-editor refactors, Aider when I'm offline (local model fallback). I keep a `.cursorrules` / `CLAUDE.md` file per project with conventions: "Use server actions for mutations. Prefer shadcn/ui. Error toasts via sonner. Never use `any`." This file is the single biggest quality lever.

## Pricing: The Honest Part

I kept my hourly rate and took on more clients. I could've raised rates. I didn't, mostly because I wanted volume data first. After 14 months I have enough to say: my effective hourly went up (same rate, fewer hours per project), client satisfaction stayed at 4.9/5, and revision requests dropped about 30%.

The trade-off I promised: **I spend more time reviewing than I used to spend writing.** Reviewing is a different cognitive load. Some days I'd rather just write the code. Also, agent-generated code has a subtle "sameness" — it gravitates toward common patterns, which is fine until a client wants something genuinely unusual, at which point I'm slower than before because I have to fight the agent's defaults.

## Numbers, Concretely

- Avg project size: 35-50 hours of "traditional" estimate
- Actual hours now: 9-14
- Monthly revenue: ~$14k (up from ~$6k, same hours worked, more projects)
- Revision rate: down ~30%
- One client churned specifically because turnaround was "too fast to trust" — yes, really

## If You're Starting

Don't automate your whole workflow at once. Pick one repetitive task type (for me it was CRUD replication) and agent-ify just that. Measure hours for 3 projects. Then expand. And keep a "what the agent got wrong" log — mine has 40 entries and it's the most valuable doc in my repo.

The leverage is real, but it's leverage on *mechanical* work, not on thinking. Clients still hire me for judgment. That part hasn't changed and probably won't.
