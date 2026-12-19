# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Three months ago I was turning down work. Not because I didn't need the money—because I physically couldn't deliver it on time. Then I built a small fleet of AI agents that now handle research, first drafts, client onboarding documents, and code scaffolding. My billable hours dropped 40% while revenue stayed flat. Here's the system.

## The Agent Roster

I run four specialized agents through a local orchestration layer (LangGraph, self-hosted). Each has a narrow job description and a strict output contract.

**Research Agent** — Takes a project brief, pulls 15-20 sources via SerpAPI and academic APIs, returns a ranked briefing doc with citations. Cost: ~$0.12 per brief. Saves me 90 minutes.

**Drafting Agent** — Writes the first pass of blog posts, technical docs, and proposal sections. Trained on my last 50 delivered pieces (fine-tuned Llama-3-70B on RunPod). Output passes my "would I put my name on this" test about 60% of the time. The other 40% needs heavy rewriting—but it's still faster than blank page.

**Onboarding Agent** — Generates the standard packet: scope doc, timeline, communication protocol, access request checklist, invoice schedule. Customized per client from a 12-question intake form. Used to take 45 minutes. Now takes 3.

**Scaffold Agent** — Spins up repo structure, CI config, Docker files, test harness, and README skeleton for the stack in the project spec. Rails, Next.js, FastAPI, Go—it knows my conventions. Saves 2-3 hours of boilerplate.

## The Orchestration Layer

I don't chat with these. They run on triggers.

New project in Notion → webhook → Research Agent → result appended to project page → Slack ping. I review, add context, move status to "Drafting" → Drafting Agent runs → I edit → "Client Review" → Onboarding Agent fires if accepted.

The scaffold agent runs on a separate trigger: new repo created in my GitHub org with a specific label.

All state lives in Notion. Agents read/write via API. No human-in-the-loop for the mechanical steps.

## Concrete Numbers

| Task | Before | After | Time Saved |
|------|--------|-------|------------|
| Research/briefing | 90 min | 12 min review | 78 min |
| First draft (1500 words) | 2.5 hrs | 45 min edit | 1 hr 45 min |
| Onboarding packet | 45 min | 3 min review | 42 min |
| Repo scaffold | 2.5 hrs | 8 min review | 2 hr 22 min |

Average project: 3-4 of these tasks. That's 5-6 hours reclaimed per engagement.

Revenue impact: I took on 3 additional clients last quarter without hiring. The math works because the marginal cost of an agent run is pennies.

## The Stack (Specific Versions)

- **Orchestration**: LangGraph 0.1.20 (pinned—breaking changes are frequent)
- **Models**: Llama-3-70B-Instruct (quantized 4-bit, RunPod A100), GPT-4o for final polish only
- **Search**: SerpAPI (paid tier, 5k searches/mo), Semantic Scholar API (free)
- **Vector store**: Qdrant local, 2M chunks from my swipe file
- **Hosting**: RunPod for inference, Railway for orchestration webhooks
- **Monitoring**: LangSmith (free tier) for trace debugging

Total infra cost: ~$180/month. One extra project covers it.

## Where It Breaks

The drafting agent hallucinates API signatures. Not occasionally—systematically. It invents parameters that don't exist, especially for newer library versions. I caught this after a client flagged a code sample that wouldn't compile.

Fix: I added a verification step. The agent now outputs a "confidence score" per code block based on whether the signature exists in my indexed docs. Below 0.85 = flagged for manual check. Still slips through ~15% of the time.

This is the trade-off: speed for a new class of subtle errors. I spend less time writing, more time verifying. Different cognitive load. Some days I miss the flow state of drafting from scratch.

## What I Won't Automate

Client calls. Pricing strategy. The "no" conversations. Scope creep negotiations. The parts where judgment, relationship, and reputation live.

Agents handle the *execution layer*. I keep the *trust layer*. That boundary is the only reason clients stay.

## Getting Started (If You Want This)

1. Pick **one** repeatable task you hate. Not "writing"—"writing onboarding packets." Specificity matters.
2. Collect 20-30 examples of your good output. That's your training/eval set.
3. Build a minimal prompt chain. Test against your examples. Measure pass rate.
4. Wrap in a webhook trigger. Remove yourself from the loop.
5. Track time saved vs. error rate for 10 runs. Decide if it's worth the maintenance tax.

Maintenance tax is real. Model updates break prompts. APIs change. I spend ~4 hours/month fixing agent regressions. Factor that in.

---

The system isn't magic. It's a pile of narrow, brittle tools held together by orchestration and my willingness to babysit them. But 40% is 40%. I'll take it.
