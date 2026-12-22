# Freelancing with AI agents

# I Built a Freelance Workflow Around AI Agents — Here's What Actually Survived Six Months

I've been freelancing on Upwork and direct contracts since 2019. Last year I stopped treating AI as a fancy autocomplete and started treating agents as junior contractors I could delegate real sub-tasks to. Six months in, my billable hours went up while my working hours stayed flat. Not because I worked harder — because I stopped doing work an agent could do better and faster than me at 2 AM.

This is what survived. Not the hype.

## The Stack I Actually Use

I keep it boring on purpose. Boring tools break less.

- **LangGraph** for orchestration. State machines are easier to debug than chains of prompts.
- **Claude** (via API) for anything needing judgment — code review, client-facing drafts, summarizing long threads.
- **GPT-4o** for structured extraction — pulling requirements out of messy client emails, turning meeting notes into task lists.
- **Playwright** for browser automation when an agent needs to scrape a competitor's pricing page or check a staging deploy.
- **SQLite** for state. Not Postgres. I'm one person. SQLite survives everything.

I run agents locally in Docker containers on a $40/month VPS. Total infra cost: about $60/month including API spend. That number matters because it's the threshold I measure everything against.

## The Three Agents That Earn Their Keep

### 1. The Scope Reader

Clients send 800-word emails where the actual deliverable is buried in paragraph four. I built an agent that reads inbound messages, extracts explicit requirements, flags ambiguity, and outputs a structured brief I review in two minutes instead of twenty.

The prompt is not magic. It's a JSON schema with fields: `deliverable`, `deadline_mentioned`, `ambiguous_points`, `suggested_questions`. I force the model to populate every field or say "unknown." Empty fields are the feature, not the bug — they tell me what to ask before I quote a price.

This agent alone probably saves me six hours a week. More importantly, it reduced scope creep on three projects because I caught ambiguous requirements before signing.

### 2. The Code Reviewer

Before I push a PR to a client repo, an agent reviews it against the client's style guide and a checklist I maintain: error handling, logging, no hardcoded secrets, tests for edge cases. It posts comments like a real reviewer.

Honest result: it catches about 70% of what a good human reviewer would catch. It misses architectural problems and anything requiring business context. But it catches the embarrassing stuff — the missing null check, the debug console.log, the typo in a variable name. Those are the comments that make you look careless.

I run this on every commit. Cost per review: roughly $0.03.

### 3. The Status Reporter

Every Friday, an agent pulls my git commits, completed tasks from my tracker, and time logs, then drafts a client update email. I read it, edit maybe two sentences, and send.

Clients love it. I used to forget these entirely, which is why two of my early contracts didn't renew. Now it's automatic and consistent.

## The Workflow Itself

Here's the shape of a project now:

1. Client emails. Scope Reader extracts brief. I review, ask clarifying questions, quote.
2. I code. Code Reviewer checks every commit. I fix what it flags, ignore what's wrong.
3. Status Reporter drafts weekly updates. I edit and send.
4. Final delivery. A separate "delivery checker" agent compares the final code against the original brief's requirements list. If something's missing, it tells me before the client does.

That last step is the one I'm proudest of. It's embarrassing how many times I've shipped a feature and forgotten a sub-requirement from week one. The checker catches maybe one in five projects. That's enough to justify its existence.

## The Honest Trade-off

Here's the thing nobody in the "AI will 10x your freelance income" crowd tells you: **agents make you faster at producing, but they don't make clients pay more.**

My hourly rate hasn't changed. What changed is I can take on more projects simultaneously without quality dropping. That's a real gain — my monthly revenue is up about 35% — but it came from capacity, not pricing power. Clients still negotiate hard. The market doesn't care that I used an agent.

The second honest limitation: agents fail silently in ways that cost you trust. Three months ago, the Scope Reader hallucinated a deadline that wasn't in the client's email. I quoted a tighter timeline based on its output, missed it, and had to apologize. Now every agent output that affects a client commitment gets a human read. No exceptions. The time I save on the other end pays for that review.

## What I'd Tell Someone Starting

Don't build agents for things you do once. Build them for things you do weekly and resent. The resentment is the signal — it means the task is repetitive, bounded, and verifiable, which is exactly what agents handle well.

Start with one. The Status Reporter is the easiest win because failure is cheap — a bad draft just gets edited. Don't start with code generation. It's the most tempting and the most dangerous, because bad code ships to production and ruins your reputation.

And measure everything in dollars. My agent stack costs $60/month. If it doesn't save me at least $600/month in time or win me one extra contract, it's a hobby, not a business. Track it like a business.

That's it. No magic. Just boring infrastructure that compounds.
