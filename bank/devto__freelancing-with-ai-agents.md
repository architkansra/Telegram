# Freelancing with AI agents

# I've Been Running AI Agents Alongside My Freelance Work for Over a Year — Here's What Actually Changed

I run a one-person freelance practice. Web development, technical writing, the usual grab-bag of things that pay rent. About a year ago I started wiring AI agents into my workflow — not as chat toys, but as actual delegated tasks with guardrails.

I want to describe what that looks like in practice, what it's worth to me in concrete numbers, and where it falls on its face.

## The Setup: Three Agents, Three Roles

I don't use a single monolithic AI assistant. I run three separate agent configurations, each with a narrow job description and its own system prompt.

**Agent 1: The Researcher.** Before I write a single line of code or prose for a client, I feed the Researcher a brief — even a rough one. It pulls documentation patterns, identifies edge cases, surfaces API constraints. I give it permission to browse and read but not to produce final output. It gives me a structured brief in roughly 90 seconds that would take me 20–40 minutes to assemble manually.

**Agent 2: The Drafter.** This one takes the Researcher's output and produces first-pass deliverables: code scaffolds, article drafts, component implementations. It never talks to the client. Everything it produces goes through me.

**Agent 3: The QA Pass.** After I've edited the Drafter's output into something I'd actually sign my name on, I run it past the QA agent. This one checks for logic errors in code, factual claims in writing, broken internal links, tone inconsistencies. It flags issues with a confidence score. Anything above 0.7 gets my attention.

## What This Is Worth in Hours

My billing rate is $95/hour. Here's where the time savings land on a typical mid-size project (say, a 5-page marketing site with CMS integration):

| Task | Before agents | With agents |
|------|--------------|-------------|
| Research & scoping | 3–4 hours | 1–1.5 hours |
| First draft / scaffold | 6–8 hours | 2–3 hours (I edit heavily) |
| QA and bug hunting | 2–3 hours | 0.5–1 hour |
| **Total** | **11–15 hours** | **4–5.5 hours** |

That's roughly a 60–65% reduction on the mechanical parts. I still spend real time on architecture decisions, client communication, and the creative judgment calls that no agent can make. But the grunt work — assembling context, writing boilerplate, catching typos and logic gaps — that's gone.

Over a month, across 3–4 projects, this nets me an extra 25–35 hours. I don't bill all of it. I use some of it for the editing pass (which is non-trivial) and some of it for actually taking a lunch break without eating at my desk.

## The Editing Pass Is the Hidden Cost

Here's what nobody talks about: AI-drafted output requires *more* editorial attention than writing from scratch, not less. Not because it's bad — often it's 80% correct — but because you have to verify everything. You're in a mode where you're reading critically rather than generating. That's mentally different from composing.

My rule: I budget the same *review* time for agent output that I would have spent *creating* the artifact. So a 2-hour scaffold from the Drafter still gets 2 hours of my focused review. The savings come from not having to stare at a blank file, not from the review being trivial.

## What I'd Never Delegate to an Agent

- Client communication. Not the tone, not the words, not the follow-ups.
- Architectural decisions. Which database, which framework, which trade-off between speed and maintainability.
- Pricing and scoping. An agent can't feel the weight of saying a number to a human who's nervous about cost.
- Creative direction. Brand voice, visual hierarchy, narrative structure — these require taste that I don't trust a model to have.

## The Honest Limitation

Agents hallucinate with confidence. Not occasionally — *routinely*. In code, they'll reference a function that doesn't exist in the version of a library you're using. In prose, they'll state a fact with such clean syntax that you almost click through to verify it. Almost, but not always.

My mitigation: the QA agent exists specifically because the Drafter agent cannot be trusted to catch its own errors. But the QA agent also has false negatives. I'd estimate that roughly 1 in 10 agent-caught errors slips through both passes. On a code project, that's caught in testing before deploy. On a writing project, it means I send a correction email occasionally. That's the tax.

## Tools I Use

- **Claude (Anthropic)** for the Researcher and Drafter — I find its reasoning more reliable for multi-step tasks.
- **Custom system prompts** stored in a local repo, version-controlled, so I can iterate on them the same way I iterate on code.
- **A simple Python orchestrator** (about 200 lines) that chains the three agents sequentially. Nothing fancy — no LangChain, no agent framework overhead. Just sequential API calls with structured prompts and responses.
- **A checklist file** that the QA agent references, specific to each project type.

The orchestrator is the most important piece. It lets me define exactly what context passes between agents, which means I can tune the pipeline without rewriting prompts every time I change tools.

## Getting Started (If You Want to Try This)

1. Pick one repetitive task in your workflow. Not the hardest thing — the most *mechanical* thing.
2. Write a system prompt that describes exactly what that task involves, with examples of good output.
3. Run it manually for a week. Feed it inputs, check outputs, note failures.
4. Refine the prompt until you trust it 80% of the time.
5. Build a review habit around the remaining 20%.

Don't try to automate your whole practice on day one. Automate one task. Master it. Then add another.

The freelancers I see struggling with AI are the ones who tried to replace themselves all at once. The ones who are actually profiting are the ones who treated agents like junior contractors — useful, fast, but requiring supervision and a clear brief.
