# AI agent workflows

# My 3-Agent Workflow That Cuts Client Research From 6 Hours to 45 Minutes

I used to bill clients for a full day of research before writing a single word. The work was real—reading forums, skimming docs, pulling quotes—but most of it was mechanical. So I broke the job into three agents and kept the one part I actually enjoy: deciding what matters.

Here is the exact setup I run on client projects. It is not flashy. It is a pipeline I can explain to a client in two sentences, which matters more than the tech stack.

## The three agents

**Agent 1 — Researcher.** Given a niche and a target audience, it searches 12–15 sources: docs, changelogs, Reddit threads, and one or two competitor landing pages. It returns raw excerpts with URLs, not summaries. I want the receipts, not opinions.

**Agent 2 — Extractor.** It takes those excerpts and pulls structured facts: pricing tiers, feature limits, common complaints, repeated phrases users actually say. Output is a JSON object with five keys: `pricing`, `limits`, `complaints`, `language`, `gaps`.

**Agent 3 — Drafter.** It reads the JSON and writes a one-page brief: problem statement, three positioning angles, and five headline options. It never writes the final article. Final copy is mine.

## Tools and cost

- Orchestration: n8n (self-hosted, one workflow, 22 nodes)
- Research calls: SerpAPI + a headless fetch of the top results
- LLM calls: Claude Sonnet for extraction, GPT-4o for drafting the brief
- Typical run: ~1,800 tokens in, ~900 out, about $0.04 in API cost per brief

The whole run takes 6–9 minutes of agent time. I spend the next 30–40 minutes reading the brief, checking two or three claims against the original sources, and writing.

## The step-by-step I actually follow

1. Fill a form with: niche, audience, one competitor URL, and a "must avoid" list (usually two or three overused buzzwords).
2. Researcher runs. I glance at the URL list before letting it proceed—if three results are junk, I kill the run and tighten the query.
3. Extractor runs. I scan the JSON for anything that looks invented. Prices and limits get a second look.
4. Drafter runs. I read the brief like a client would.
5. I write the final deliverable from the brief, not from the raw research. The brief is the filter.

## The honest trade-off

Agents hallucinate citations confidently. The Researcher once returned a "quote" from a forum thread that did not contain those words. It was close enough that I almost used it. Now I verify the top three claims in every brief against the original URLs—adds about 8 minutes, but it is the difference between a useful assistant and a liability.

The other cost is taste. The Drafter's headline options are competent and forgettable. I treat them as a starting list, not a menu. If I ship them unchanged, the work sounds like everyone else's.

## When I would not use this

For a topic where the source material is thin—new products with under 50 reviews, or niche B2B tools with no public docs—the Researcher returns noise, and the Extractor amplifies it. In those cases I go back to reading primary sources by hand. The 6-hour method still wins when the internet has not caught up to the product.

If you build something like this, keep the agents boring. Give each one a narrow job, make the handoff explicit, and never let the last agent publish. The value is not automation; it is that I stop paying attention to steps that do not need my judgment.
