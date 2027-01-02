# AI agent workflows

# The Agent Workflow That Actually Survived My Week: Research, Draft, Review

I stopped calling them "agents" for about three weeks. The word had stopped meaning anything — every Zapier chain, every chatbot with a system prompt, every cron job scraping a website had become an "agent." I went back to calling them workflows, and that single rename fixed most of my design problems.

Here is the workflow I've run longest without rebuilding it. It turns a vague question into a draft with citations, and it takes roughly twelve minutes of my attention instead of two hours.

## The Problem I Was Actually Solving

I write technical posts. The slow part was never the writing — it was the middle: "find three credible sources, check whether they contradict, pull the numbers, then figure out what's actually new to say." I'd open fifteen tabs, lose track, and re-research things I'd already researched last month.

So the goal wasn't automation. It was offloading the *search and synthesis* while keeping the *judgment* in my hands.

## The Workflow, Step by Step

Four stages. Each one is a separate component with its own prompt and its own failure mode. That separation is the whole point — when something breaks, I know which step broke.

**1. Intake.** A short form (I use a simple Notion database, but any form works) with three fields: the question, the audience, and a "why now" sentence. That last field is the one I never skip. If I can't write why the question matters, the workflow stops. This alone killed about a third of my half-baked ideas before any model got involved.

**2. Research agent.** This is the only part that calls tools. It gets the question plus a budget: "Find 4-6 primary sources. Prefer papers, official docs, and dated interviews. Return a list with one-sentence summaries and a confidence score per source. Do not summarize the content yet." The "do not summarize yet" instruction matters more than anything else in the prompt — if it summarizes early, it anchors on its own framing and I can't recover the raw facts.

I cap this at six sources deliberately. Eight sounds more thorough but produces synthesis mush. Six forces ranking.

**3. Synthesis pass.** A second component, no tools, takes the source list and writes a structured brief: key claims, points of disagreement, numbers with units, and a section labeled "what I could not verify." That last section is non-negotiable. It's the part I read first. If it's empty, I don't trust the brief — empty means the model smoothed over uncertainty, which is the most common failure mode.

**4. Draft.** The draft prompt gets the brief plus a style file I keep updated: sentence-length targets, banned phrases, a handful of my own paragraphs as examples. It writes a first draft with inline citation markers. I then read it against the brief, not against the sources. Reading against sources is how I used to spend two hours.

## The Numbers

- Attention time: about 12 minutes per post, down from roughly 2 hours.
- Sources actually used in final posts: 3.2 on average. Down from 8-10 tab opens. The workflow didn't reduce reading; it reduced *rereading*.
- Drafts I reject and restart: about one in five. When that happens it's almost always because the intake "why now" was weak.
- Cost: under $0.40 per run in API calls. The research step dominates because of tool calls and long contexts. I could cut this by 60% with a smaller model for synthesis, but the quality drop on disagreement-detection was measurable, so I didn't.

## One Honest Limitation

The workflow is bad at *novel* claims. If the answer is "nobody has written about this yet, but here's a pattern I noticed," every stage fights me. The research agent overconfidently generalizes from adjacent topics. The synthesis pass fills gaps with plausible-sounding continuity. The draft reads smoothly and is wrong in a way that's hard to catch because it's internally consistent.

My workaround: for posts where the core claim is mine, I skip stages 2 and 3 entirely and write from notes, using only stage 4's style file. The workflow is a research assistant, not a thinking partner. I tried making it a thinking partner for a month. It was polite, fast, and subtly homogenizing — every post started converging toward the same "balanced overview" shape. Turning that off was the second-best decision I made. The best was renaming "agents" to "workflows."

## When I Don't Use It

- Anything involving my own codebase or client work. The context is too specific and the leakage risk isn't worth it.
- Opinion pieces. The structure imposes too much "here are both sides" and flattens the stance.
- Time-sensitive monitoring (alerts, scrapers). Different tooling, different failure modes.

## What I'd Tell Someone Starting

Build stage 3 first. The "what I could not verify" section is the cheapest, highest-leverage addition you can make to any agent pipeline, and it costs nothing except a line in a prompt. Everything else — tools, orchestration, evals — is secondary until you can reliably see where the model is uncertain.

Start with a manual loop. Run each stage by hand for five real tasks before automating the handoffs. You'll discover the seams — the places where the output of one stage needs reshaping before the next stage can use it — and those seams are where automated pipelines quietly fail. Automating before finding them just makes the failures faster.
