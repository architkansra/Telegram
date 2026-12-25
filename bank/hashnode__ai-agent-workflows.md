# AI agent workflows

# I Run a 4-Agent Workflow for Content Production: Here's the Exact Setup

I used to write every article by hand, then edit by hand, then format by hand. It worked, but it capped me at about three pieces a week. Today I run a small agent pipeline that lets me ship eight to ten, and the quality hasn't dropped. Here's the exact setup, the numbers, and the one thing that still breaks.

## What an "agent workflow" actually means here

I'm not talking about a single chatbot prompt. An agent, in my setup, is a small scoped program with one job, a defined input, a defined output, and the ability to call one or two tools. Four of them chained together is my content engine. Each one is dumb on its own. The value is in the seams between them.

## The four agents

**1. The Brief Agent.** Input: a topic string and a target keyword. Output: a structured brief — search intent, three angle options, an outline with section headers, and five questions the article must answer. It runs on a local 8B model via Ollama because this task is pattern-heavy, not creativity-heavy. Average runtime: 40 seconds.

**2. The Draft Agent.** Input: the approved brief. Output: a full draft in markdown, roughly 1,200 to 1,800 words. This one uses a larger hosted model because prose quality matters most here. I pass the brief as a system prompt with strict constraints: no intro fluff, no "in this article," every section must open with a concrete claim. Runtime: 90 seconds.

**3. The Fact-Check Agent.** Input: the draft plus the source brief. Output: a list of claims flagged as unverified, plus suggested citations. It does not rewrite. It only annotates. This is deliberate — letting an agent rewrite introduces drift I can't trace. Runtime: 30 seconds.

**4. The Format Agent.** Input: the annotated draft. Output: final markdown with front matter, slug, meta description under 155 characters, and an OG image prompt. Pure deterministic code, no model. Runtime: under a second.

## The glue between them

A simple Python orchestrator using a queue. Each agent writes its output to a JSON file in a `runs/` directory keyed by run ID. The orchestrator reads the file, validates the schema with Pydantic, and passes the payload forward. If validation fails, the run halts and I get a Slack message. No agent talks to another agent directly. That single rule has saved me from at least a dozen silent failures.

## Real numbers after six weeks

- Throughput: 3 articles per week to 8-10 per week
- Human time per article: from ~4 hours to ~45 minutes (mostly review and the final edit pass)
- Cost: roughly $0.18 per article in API calls, plus local compute
- Rejection rate at final review: about 1 in 7 drafts gets thrown out and regenerated

## The honest limitation

The Fact-Check Agent is the weakest link, and I'll be upfront about it. It catches roughly 60% of claims that need sourcing. The other 40% slip through, especially anything involving a statistic with a real-sounding source name. My fix is a final human read-through that takes 10-15 minutes. I tried making the agent stricter — rejecting any draft with more than two unverified stats — and it just rejected everything, including drafts with correct, well-sourced numbers, because it couldn't verify them either. Aggressive automation here created more work, not less. So I kept the loose version and accepted the human pass.

## If you want to build your own

Start with two agents, not four. A Brief Agent and a Draft Agent will get you 80% of the value. Add the Fact-Check Agent only after you have real failure data showing what claims your drafts get wrong. Add the Format Agent last — it's the only one that's just code, and it's the easiest to write, so it's tempting to build first. Don't. Build it when the pipeline above it is stable.

One more thing: pin your model versions. I lost a weekend to a silent prompt-behavior change when a hosted model updated underneath me. Now every agent config has an explicit version string, and I only bump versions on purpose.

The pipeline isn't magic. It's four small programs and a queue. But it's the first workflow I've built where the boring parts stay boring and the creative parts stay mine.
