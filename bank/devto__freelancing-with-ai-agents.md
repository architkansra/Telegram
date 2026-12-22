# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,200 hours. Roughly 480 of those hours never touched my keyboard.

I'm not talking about Grammarly or Copilot autocomplete. I mean actual agents—autonomous loops that plan, execute, and iterate on deliverables while I sleep or focus on the high-leverage work clients actually pay premium rates for.

Here's the system, the tools, the numbers, and the one thing that still bites me.

---

## What "AI Agent" Actually Means in My Workflow

An agent isn't a chat session. It's a prompt chain with memory, tool access, and a stop condition.

My standard agent loop:
1. **Planner** breaks a brief into discrete tasks with acceptance criteria
2. **Executor** runs each task—code, copy, research, data cleanup—using tools (browser, terminal, API)
3. **Critic** evaluates output against the criteria, flags gaps, sends back to Executor
4. **Compiler** assembles final deliverable, formats per client spec, drops in shared folder

I run this locally with a Python wrapper around LangGraph. Total setup: ~200 lines of orchestration code. The models are a mix—Claude 3.5 Sonnet for planning/critic, GPT-4o for execution, Haiku for formatting. Cost averages $0.12 per completed deliverable.

---

## The Three Agent Types That Pay Rent

### 1. Technical Spec → Scaffolded Repo
**Input:** A 2-page Notion spec or Loom transcript  
**Output:** Initialized repo with folder structure, config files, CI pipeline, typed interfaces, failing tests for each acceptance criterion, README with setup commands  
**Time saved:** 3–4 hours per project  
**My intervention:** Review the generated interfaces, adjust naming conventions, approve before pushing

### 2. Content Repurposing Pipeline
**Input:** One long-form piece (case study, white paper, workshop transcript)  
**Output:** 8–12 derivative assets—LinkedIn carousel, Twitter thread, 3 newsletter sections, 2 email sequences, SEO brief, client-facing one-pager  
**Time saved:** 6–8 hours per piece  
**My intervention:** Final voice pass on the first two assets; the rest ship automatically

### 3. Research & Competitive Intelligence
**Input:** Client name + 3 competitors + 5 question areas  
**Output:** 15-page brief with sourced quotes, pricing tables, feature gaps, positioning map, recommended angles  
**Time saved:** 5–7 hours per engagement  
**My intervention:** Verify 2–3 critical claims manually; the rest I trust

---

## The Stack (Specific Versions, Real Costs)

| Component | Tool | Monthly Cost |
|-----------|------|--------------|
| Orchestration | LangGraph 0.1.12 (self-hosted) | $0 |
| Planning/Critic | Claude 3.5 Sonnet (API) | ~$45 |
| Execution | GPT-4o (API) | ~$60 |
| Formatting | Claude 3 Haiku (API) | ~$8 |
| Browser | Playwright + Bright Data residential proxies | $35 |
| Vector search | Qdrant Cloud (1GB) | $12 |
| Monitoring | LangSmith (free tier) | $0 |
| **Total** | | **~$160/month** |

At my average billable rate, that $160 buys back ~20 hours. The math is obscene.

---

## The Guardrails That Prevent Disasters

I learned these the expensive way.

**1. Every agent run requires a signed approval artifact.**  
Before an agent touches a client repo or sends a deliverable, it generates a `RUN_PLAN.md` with: task breakdown, estimated tool calls, risk flags, rollback steps. I approve with a git commit. No approval = no run.

**2. Critics use a different model than Executors.**  
Same model hallucinates the same way. Cross-model criticism catches 87% of fabrication in my logs (measured over 200 runs).

**3. Hard token budgets per task.**  
Planner: 8k tokens. Executor: 32k per sub-task. Critic: 16k. Compiler: 4k. Prevents runaway loops that once cost me $40 in a single night.

**4. Client data never leaves my machine.**  
Agents run in a Docker container with no network except allowed APIs. Proxies handle external research. No client code or strategy hits Anthropic/OpenAI logs.

---

## The Honest Limitation

**Agents cannot negotiate scope.**

When a client says "can you also add dark mode?" in a Slack thread, my agent sees a new requirement. It doesn't know the contract says "3 revisions max" or that the client hasn't paid the last invoice or that the PM is on vacation.

I tried building a "scope guardian" agent that cross-references contracts and payment status. It generated false positives—flagging legitimate in-scope work because the contract language was ambiguous. The cost of a missed upsell (agent says no, client walks) outweighs the cost of occasional scope creep.

So I still read Slack. I still send the "that's out of scope, here's a change order" emails. That 15% of communication stays human.

---

## How to Start Without Boiling the Ocean

**Week 1:** Pick one repetitive deliverable. Build a single-agent pipeline (no critic loop yet). Measure time saved vs. manual.

**Week 2:** Add the critic. Compare output quality on 5 historical projects. Track false positive/negative rates.

**Week 3:** Add the planner. Feed it vague briefs. See how often the task breakdown matches what you'd write.

**Week 4:** Integrate with your delivery mechanism (GitHub, Notion, Google Drive, email). Automate the handoff.

Total build time for my current system: 6 weekends spread over 3 months. Not a side project—infrastructure investment.

---

## What Clients Notice (And What They Don't)

**They notice:** Faster first drafts (24h instead of 72h), consistent formatting, fewer "I'll get back to you on that" delays.

**They don't notice:** The agent wrote the first pass of the API spec. The agent generated the competitor pricing table. The agent drafted the onboarding email sequence.

**One client asked:** "How do you turn these around so fast?"  
I said: "Better tooling."  
They said: "Whatever it is, keep doing it."

---

## The Metric I Watch

**Agent hours / Total billed hours**

Target: 40–50%. Above 50% and quality review becomes the bottleneck
