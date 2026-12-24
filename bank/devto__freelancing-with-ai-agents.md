# Freelancing with AI agents

# Freelancing with AI Agents: What Actually Works After 8 Months of Trying

I started using AI agents in my freelance workflow the way most people do: skeptically, in small doses, and mostly to avoid the parts of client work I dislike. Eight months later, they're embedded in roughly 60% of my billable hours. Not in the way most Twitter threads promise. In a much messier, more specific way that I think is actually useful to talk about.

Here's what I learned.

## What I Mean by "AI Agent"

Before anything else, let me define the term, because half the confusion in this space comes from people using it to mean different things.

When I say "AI agent," I mean a system that can take a multi-step task, plan sub-tasks, execute them using tools (file system, browser, APIs, code execution), and iterate on results without me holding its hand at every step. A chatbot that answers questions is not an agent. A coding assistant that autocompletes lines is not an agent. An agent is something I can hand a spec and come back to in 20 minutes with a draft.

The ones I've used seriously: Claude Code, Cursor's agent mode, OpenAI's Codex CLI, and a custom LangGraph pipeline I built for research tasks. I'll reference these specifically rather than generically.

## Where Agents Actually Earn Money

Let me be concrete about revenue, because vague claims are useless.

**1. First-draft code for known frameworks**

My typical deliverable is a web app feature: Next.js front-end, Supabase back-end, Stripe integration. I used to quote 3-4 days for a feature like "add subscription management with upgrade/downgrade flows." With an agent scaffolding the boilerplate, writing the Supabase RLS policies, and generating the Stripe webhook handlers, I'm down to 1-1.5 days. I charge the same. The client doesn't care how I produced it; they care that it works and ships on time.

The agent doesn't write all of it. It writes maybe 70% of the first pass. I still review every line, test edge cases, and handle the integration points. But the blank-page phase — which used to eat 40% of my time — is essentially gone.

**2. Data cleaning and transformation**

This is the sleeper use case. Clients constantly have messy CSVs, broken APIs, inconsistent schemas. I built an agent workflow that takes a raw data dump, infers the schema, proposes a transformation, and executes it in Python with pandas. A task that used to take me 6 hours now takes 90 minutes, including review. I charge a flat rate per file, so the margin improvement is significant.

**3. Documentation and test generation**

Not glamorous, but clients pay for it. "We need tests for this module" is a common request. An agent can generate a reasonable test suite from the source code. I review, prune the useless tests (there are always some), add edge cases the agent missed, and ship. What used to be a full day is now 3 hours.

**4. Research synthesis**

I do a lot of market research for clients — "what are the top 5 competitors doing with their pricing pages" type work. An agent with browser access can crawl, screenshot, extract pricing tiers, and produce a comparison table. I add analysis and recommendations. This is maybe 30% faster, not transformative, but meaningful.

## Where Agents Don't Help (And Where They Hurt)

I want to be honest about the other side.

**Architecture decisions.** Agents are bad at this. They'll confidently propose a microservices split for a CRUD app. They'll suggest Redis caching where a Postgres index would do. Every architectural recommendation I've gotten from an agent has needed significant revision. I stopped asking for architecture input and now make those calls myself.

**Client communication.** Zero help here, and I don't think agents will be useful for this soon. Clients want to feel heard. They want someone who understands their business context. An agent can draft an email, but the judgment about what to say, when to push back, when to say "that's out of scope" — that's the actual freelance skill. I've tried using agents for status updates. Clients noticed. Not in a good way.

**Debugging production issues.** Surprisingly weak. Agents are good at generating code but poor at diagnosing why a specific deployment is failing at 2am. They'll suggest checking logs (obvious), then propose restarting the service (obvious), then start guessing. Real debugging requires understanding the system's history, recent changes, and implicit assumptions. I still do this manually.

**Anything requiring taste.** UI polish, copywriting, naming things. Agents produce functional but generic output. A client once said my AI-generated copy "felt like a template." She was right. I rewrote it.

## My Actual Workflow

Here's the concrete setup. I'm not special — anyone can replicate this.

1. **Task intake.** Client request comes in. I write a spec in a markdown file: what's being built, acceptance criteria, constraints, tech stack. This takes 15-30 minutes and is the most important step. Vague specs produce bad agent output.

2. **Agent kickoff.** I paste the spec into Claude Code with the repo open. I give it the first sub-task (usually "scaffold the database schema and migrations"). I watch it work for 5 minutes to make sure it's on track, then I go do something else.

3. **Review checkpoint.** I come back, review the diff, run tests, fix issues. Usually 20-30 minutes of manual work per checkpoint.

4. **Iterate.** Move to next sub-task. Repeat.

5. **Final pass.** Full manual review. Integration testing. Client-specific edge cases. This is where I earn my rate.

The key discipline: **I never merge agent output I haven't read.** I've seen agents introduce SQL injection vulnerabilities, use deprecated APIs, and silently drop error handling. Reading the diff is non-negotiable.

## Pricing and the Ethics Question

I charge the same rates as before. Some freelancers charge less because they're faster. I think that's a mistake — you're selling outcomes, not hours. If you deliver the same quality faster, that's your efficiency to capture.

The ethics question: should I tell clients I use AI? My answer is yes, when asked directly. I don't lead with it, but I don't hide it either. Most clients don't care. One client asked me to not use AI on their codebase; I respected that and priced the project higher. Another asked for a discount because "the AI is doing the work." I declined and they found someone cheaper. That's fine — we weren't a good fit.

## The Honest Limitation

Here's the trade-off nobody talks about: **using agents well requires more discipline, not less.**

When
