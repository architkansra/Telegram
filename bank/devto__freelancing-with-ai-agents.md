# Freelancing with AI agents

# How I Run a Freelance Dev Business With AI Agents Doing the Boring 60%

I charge $85/hour for full-stack work. The reason I can hit that rate without burning 50 hours a week is that I've offloaded roughly 60% of the repetitive parts of the job to AI agents I built and tuned myself. This is not a "ChatGPT wrote my code" story. The agents don't write production code. They handle the scaffolding, the documentation, the test scaffolding, the client status updates, and the dependency triage that used to eat my evenings.

Here's the exact setup, what it cost me to build, and where it breaks.

## What I Actually Delegate

I started by listing every task I did in a typical week for a 3-month client engagement. Then I sorted them into "requires judgment" and "requires consistency." Only the second bucket went to agents.

**Bucket I delegate to agents:**

- Generating OpenAPI specs from existing Express route handlers
- Writing Jest test skeletons (describe/it blocks with TODO assertions) from function signatures
- Drafting weekly status emails to clients from git commit logs
- Summarizing dependency update PRs: what changed, what broke, what needs manual review
- Converting Figma auto-layout exports into Tailwind component stubs
- Renaming and reorganizing migration files with timestamped conventions

**Bucket I never delegate:**

- Architecture decisions, data modeling, security review
- Anything touching money, auth, or PII
- Client negotiation, scope changes, pricing
- Final code review before merge

The dividing line is simple: if a mistake in the output costs more than 30 minutes to catch, I do it myself.

## The Agent Stack

I run four specialized agents, not one general assistant. Each has a narrow job and a strict output format.

**1. SpecWriter** — takes a route file, outputs an OpenAPI 3.0 YAML fragment. I feed it `routes/users.ts`, it returns a documented path object. I paste it into the spec and hand-edit the edge cases.

**2. TestSkeleton** — takes a source file, outputs a `.test.ts` with describe blocks matching exported functions. Empty `expect()` statements with `// TODO` comments. I fill in the assertions. This alone saves me about 90 minutes per feature.

**3. StatusDraft** — takes a week of git logs (I pipe `git log --since="7 days ago" --oneline`), outputs a three-paragraph client update: what shipped, what's in progress, what's blocked. I rewrite maybe 20% of the words. Clients can't tell the difference, and honestly the drafts are often clearer than what I'd write tired on a Friday.

**4. DepTriage** — takes a Dependabot PR diff, outputs a risk summary: breaking changes from the changelog, affected files in our codebase, recommended action (merge, test-first, or manual-review). This one required the most tuning. I had to give it a whitelist of "safe" packages (patch bumps of utils) and a blacklist (anything touching auth, crypto, or the ORM).

## What It Cost to Build

About 40 hours of my own time, spread over three weekends. I built them as a Next.js app with API routes calling a model, storing prompts in a Postgres table so I can version them. Each agent is a single system prompt plus a few-shot examples plus an output schema enforced via JSON mode. No frameworks, no agent libraries. I considered LangChain and decided the abstraction cost wasn't worth it for four prompts.

The ongoing cost is about $12-18/month in API calls at my current client load. That's less than one hour of billable work.

## The Numbers That Matter

Before agents: ~42 billable hours/week, ~12 hours of unbilled overhead (docs, tests, status emails, dep triage).

After agents: ~40 billable hours/week, ~3 hours of overhead. The overhead I keep is review time — I still read every output.

Net gain: ~9 hours/week. At my rate that's $765/week of capacity I either bill or spend on rest. I chose rest, which is the actual ROI nobody advertises.

## Where It Breaks

**The hallucination trap.** TestSkeleton once generated a test for a function that didn't exist, and I almost committed it. Now every agent output gets a manual diff review before it touches the repo. The agent saves time; the review is the tax that makes the saving real.

**Context rot.** StatusDraft sounds great for the first two months of a project, then starts recycling phrasing. I refresh its few-shot examples every quarter with real client emails I'm proud of.

**The "almost right" problem.** DepTriage flagged a major ORM update as "low risk" because the changelog didn't mention the API change that actually broke us. I now require it to quote the changelog line it based the recommendation on, so I can verify the source.

**Client trust.** I don't tell clients I use agents, but I don't lie either. If asked, I say I use automation tooling. Two clients have asked. Neither cared. One asked if it made me faster; I said yes, and we renegotiated scope rather than rate.

## The Honest Limitation

Agents are great at consistent, verifiable, bounded tasks. They are terrible at anything requiring judgment about consequences. The risk isn't that they produce wrong output — it's that they produce confident, plausible, wrong output that takes longer to catch than doing it yourself. My entire system only works because I treat every output as a draft from a competent but careless junior developer who will be fired for the third mistake.

If you take one thing from this: start with one agent, one task, one measurable hour saved. Don't build four at once. I built four because I'm stubborn, and the first two months were rough.

## The Takeaway

The freelance advantage of AI isn't doing more work. It's doing the same work with less exhaustion, which is what actually lets you charge premium rates and keep clients long-term. The agents don't make me a 10x developer. They make me a 1x developer who doesn't quit.
