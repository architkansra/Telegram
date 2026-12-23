# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,200 hours. Roughly 480 of those hours never touched my keyboard.

I'm not talking about Grammarly suggestions or ChatGPT prompts. I mean actual agents—autonomous loops that plan, execute, and iterate on deliverables while I sleep, eat, or work on the high-value parts only I can do.

Here's the system, the tools, the numbers, and the one thing that still bites me.

## The Split That Changed Everything

Most freelancers try to shove AI into their existing workflow. That's backwards. I rebuilt my workflow around what agents do well:

**Agent territory (40% of hours):**
- Research synthesis from 50+ sources
- First-draft technical documentation
- Boilerplate code with tests
- Competitive analysis reports
- SEO content outlines and first passes
- Data cleaning and formatting
- Client status reports from git logs and tickets

**My territory (60%):**
- Architecture decisions
- Client strategy calls
- Code review on agent output
- Novel problem solving
- Relationship management
- Pricing and scope negotiation

The boundary isn't "creative vs. mechanical." It's "judgment required vs. judgment optional."

## My Agent Stack (Specific Tools, Real Costs)

**Orchestration:** LangGraph (self-hosted on Railway, $18/month). I tried CrewAI, AutoGen, and plain n8n. LangGraph's state management handles my multi-step research workflows without hallucinating steps.

**Models:** 
- Claude 3.5 Sonnet for reasoning-heavy tasks (API, ~$400/month at my volume)
- GPT-4o-mini for high-volume classification and formatting (~$80/month)
- Local Llama 3.1 70B via Ollama for sensitive client data (hardware cost amortized: $0.12/hour)

**Memory:** PostgreSQL with pgvector for long-term context. Each client gets a namespace. Agents pull relevant history before starting tasks.

**Monitoring:** LangSmith ($39/month) for tracing. I catch 94% of agent errors before they reach clients.

**Total monthly cost:** ~$650. My rate is $175/hour. Break-even is 3.7 hours saved. I save 40+.

## Three Workflows That Actually Ship

### 1. Technical Discovery → Spec Document (6 hours → 45 minutes)

**Trigger:** New client intake form submitted.

**Agent loop:**
1. Research agent scrapes client's public docs, competitors, tech stack mentions (GitHub, StackShare, job postings)
2. Synthesis agent clusters findings into: constraints, opportunities, risks, unknowns
3. Spec agent drafts PRD with: user stories, API contracts, data models, acceptance criteria
4. Review agent checks against my template library for completeness
5. Output lands in Notion with "AGENT DRAFT" banner. I review, redline, finalize.

**Quality gate:** If review agent flags >3 missing sections, loop restarts with broader research scope.

**My edit time:** 20-30 minutes. Used to take 4-6 hours of interviews and writing.

### 2. Legacy Codebase Documentation (20 hours → 3 hours)

**Trigger:** Client grants repo access.

**Agent loop:**
1. Mapper agent builds dependency graph, identifies entry points, critical paths
2. Doc agent traverses graph, generates: architecture overview, module responsibilities, data flows, deployment topology
3. Gap agent cross-references against README, existing docs, issue tracker—flags drift
4. Output: Markdown files in `/docs` folder + Confluence sync.

**Quality gate:** I spot-check 5 random modules. If >1 has material errors, I re-run with tighter prompts.

**Trade-off:** Agents miss tribal knowledge. "Why this workaround exists" lives in Slack history, not code. I still need one 30-minute call with the senior dev.

### 3. Ongoing Competitive Intelligence (2 hours/week → 15 minutes/week)

**Trigger:** Monday 6 AM cron.

**Agent loop:**
1. Monitor agent checks: competitor blogs, changelogs, pricing pages, HN/Reddit mentions, job postings
2. Filter agent scores relevance (0-10) against client's strategic keywords
3. Synthesis agent produces: "This week: Competitor X launched Y, signaling Z. Recommendation: [action]"
4. Delivered as Notion page + Slack DM.

**My involvement:** I read the summary. Sometimes I ask follow-up: "Deeper on X's pricing change." Agent re-runs with focused scope.

## The Limitation Nobody Talks About

**Context rot.**

Agents don't "know" your client. They know the artifacts you've fed them. Three months in, the spec agent references a requirement that changed in a Slack thread last Tuesday. The research agent cites a competitor's old pricing because the pricing page changed but the agent's cached snapshot didn't refresh.

I've tried:
- Weekly "context refresh" runs (expensive, incomplete)
- Webhook triggers on key repos/docs (brittle, misses Slack/email)
- Asking clients to update a Notion "source of truth" (they won't)

**My current hack:** A "context auditor" agent that runs nightly, diffs current artifacts against agent memory, flags drift > threshold. I review flags Sunday night. Catches ~70% of rot. The other 30% surfaces during client calls when I say something outdated.

No tool fixes this yet. The human-in-the-loop isn't optional—it's the sync mechanism.

## Pricing With Agents In The Mix

I don't discount. I restructure.

**Old model:** $175/hr × estimated hours.

**New model:** 
- Strategy/architecture: $175/hr (capped at 20 hrs/month retainer)
- Agent-supervised delivery: $8,000/month flat for defined scope (specs, docs, research, boilerplate)
- Overage: $175/hr

Clients love predictability. I love the floor. The agent-supervised tier pays for my stack 12x over.

**Risk:** If agent quality drops, I eat the hours fixing it. That's happened twice in 14 months. Both times: model regression on a specific task type. Fixed by pinning model versions and adding regression tests to my eval suite.

## How To Start Without Rebuilding Everything

1. **Pick one repeatable deliverable** you hate doing. For me: competitive intel.
2. **Write the
