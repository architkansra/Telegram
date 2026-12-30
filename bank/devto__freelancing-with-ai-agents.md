# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing for seven years. For the first five, I did everything myself—proposals, code, debugging, documentation, client emails, invoicing. Last year I started delegating specific tasks to AI agents. Not "using AI to help." Actually delegating. There's a difference.

Here's what that looks like in practice, what broke, and what I'd tell my past self.

## The Setup That Actually Works

I run three agents through a local orchestration layer (LangGraph, self-hosted). Each has a narrow, well-defined job:

**Agent 1: Proposal Drafter**
- Input: Client brief + my portfolio CSV + rate card
- Output: First-pass proposal with scoped deliverables, timeline, and pricing
- My edit time: 12 minutes average (down from 45)

**Agent 2: Code Reviewer**
- Input: PR diff + project conventions doc + my "common issues" list
- Output: Annotated review with severity tags
- Catches: ~60% of the issues I'd find manually, plus some I miss
- False positive rate: ~15% (I still read every comment)

**Agent 3: Documentation Maintainer**
- Input: Merged PRs + existing docs + changelog template
- Output: Updated README sections, API docs, changelog entries
- My edit time: 5 minutes per PR (down from 20)

None of these are magic. They're prompt chains with memory, tool access, and eval loops I built over six weeks of evenings.

## The Numbers That Matter

| Task | Before (hrs/mo) | After (hrs/mo) | Quality Change |
|------|-----------------|----------------|----------------|
| Proposals | 8 | 2.5 | Same win rate |
| Code review | 12 | 4 | Fewer production bugs |
| Documentation | 6 | 1.5 | More consistent |
| **Total** | **26** | **8** | — |

That's 18 hours back per month. At my rate, that's roughly $4,500 of billable time I can redirect to actual development work—or not work at all.

## What Broke (And What I Fixed)

**Proposal agent hallucinated a tech stack.** Client asked for Rails. Agent proposed Node because the brief mentioned "JavaScript" once. Fix: Added a "stack confirmation" step where the agent lists detected technologies and asks me to verify before drafting.

**Code reviewer flagged my own patterns as issues.** I use early returns heavily. Agent called them "nested complexity." Fix: Fed it 50 of my PRs as few-shot examples. False positives dropped from 35% to 15%.

**Documentation agent invented API endpoints.** It extrapolated from naming patterns. Fix: Gave it read-only access to the actual OpenAPI spec. Now it only documents what exists.

**The honest limitation:** These agents cannot handle ambiguity. If a client says "make it fast" without metrics, the proposal agent either guesses wrong or stalls. I still do all discovery calls myself. That 30-minute conversation saves 4 hours of back-and-forth later.

## The Stack (Boring On Purpose)

- **Orchestration:** LangGraph (self-hosted on a $20/mo VPS)
- **Models:** Claude 3.5 Sonnet for reasoning, GPT-4o-mini for classification/extraction
- **Memory:** SQLite + vector store (Chroma) for project context
- **Eval:** Custom test harness—50 golden examples per agent, run nightly
- **Human-in-the-loop:** Simple CLI that pauses for my approval on anything client-facing

Total monthly cost: ~$180 (API + hosting). Payback period: 3 days.

## What I Won't Delegate

- Client relationship management (trust is non-transferable)
- Architecture decisions (trade-offs require context no agent has)
- Pricing strategy (market positioning is judgment, not calculation)
- Hiring/subcontracting (I've tried. Agents can't evaluate soft skills.)

## Starting Small: A 2-Week Plan

If you're curious but overwhelmed, don't build three agents. Build one.

**Week 1:** Pick your most repetitive, well-defined task. For me it was proposals. Write the prompt that produces 80% of what you'd write. Add a verification step. Measure edit time.

**Week 2:** Add memory. Feed it your last 20 examples. Build a tiny eval (5 test cases, pass/fail). Iterate until edit time drops 50%.

That's it. One agent. Two weeks. If it saves you 2 hours a month, build the second.

## The Meta Lesson

The agents didn't make me a better developer. They made me a better *editor*. I spend more time reviewing, directing, and deciding. Less time typing.

The freelancers who thrive aren't the ones who code fastest. They're the ones who decide what's worth coding—and what's worth delegating to a system they trust because they built it, tested it, and know exactly where it fails.

---

*Want the prompt templates and eval harness? I've open-sourced the skeleton at [github.com/yourhandle/freelance-agents](https://github.com/yourhandle/freelance-agents)—MIT licensed, no warranty, works on my machine.*
