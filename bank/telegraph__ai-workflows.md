# AI workflows

# How I Built AI Workflows That Actually Save Time Instead of Creating More Work

I spent six months last year building what I thought would be the perfect AI content pipeline. Three different LLMs, a vector database, custom prompt chains, and a Notion dashboard that looked impressive in screenshots. The problem? It took me forty minutes to produce one article that I could have written in thirty.

That system is now deleted. Here is what replaced it.

## The Core Principle: One Model, One Task, One Prompt

Every workflow I run now follows a single rule: each step uses exactly one model with exactly one prompt template. No chaining. No "let the output of step three feed into step four." The moment you chain, you compound hallucination rates and debugging time.

My current setup for client work:

**Research phase** — Perplexity Pro with a saved prompt that returns fifteen sources in a specific markdown table format. Cost: $20/month. Time: three minutes per topic.

**Outline phase** — Claude 3.5 Sonnet via API with a system prompt that enforces my structure: hook, thesis, three evidence sections with specific data requirements, counterargument, practical application, limitation. One API call. Forty seconds.

**Draft phase** — Same model, different system prompt. Writes section by section. I review each section before triggering the next. Total draft time: twelve minutes for a 2,000-word piece.

**Edit phase** — Me. No AI. This is where the voice lives.

## The Prompt Templates That Actually Work

I keep three text files in a folder called `/prompts`. No version control, no prompt engineering framework. Just text files I can open in any editor.

`research_prompt.txt`:
```
Return exactly 15 sources for [TOPIC] in this markdown table:
| Source | Type | Key Claim | Credibility (1-5) | URL |
Prioritize: peer-reviewed > government > established industry > primary interviews > reputable journalism. Exclude: press releases, content farms, forums. Minimum credibility score: 3.
```

`outline_prompt.txt`:
```
Create a detailed outline for [TOPIC] following this structure:
1. Hook (one specific, verifiable claim or story)
2. Thesis (one sentence)
3. Section A: [Evidence type] — minimum 2 specific data points with sources
4. Section B: [Evidence type] — minimum 2 specific data points with sources
5. Section C: [Evidence type] — minimum 2 specific data points with sources
6. Counterargument: strongest objection with evidence
7. Practical application: 3 concrete steps reader can take this week
8. Limitation: one honest constraint of this approach
Each section: 3-5 bullet points max. No fluff.
```

`draft_prompt.txt`:
```
Write ONLY Section [X] of the outline above. Voice: experienced practitioner, first person, concrete details. No hedging ("can help," "may improve"). Use specific numbers. One short paragraph per bullet point. Transition naturally to next section. 400 words max.
```

## The Tool Stack That Costs Less Than $50/Month

- **Perplexity Pro** — $20/month. Research only.
- **Claude API** — ~$15-25/month depending on volume. Outline and draft.
- **Obsidian** — Free. Local storage, markdown, links between research/outline/draft.
- **TextExpander** — $3.33/month. Inserts prompt templates with keyboard shortcuts.
- **Keyboard Maestro** — $36 one-time. Triggers the API calls from Obsidian with a hotkey.

Total recurring: ~$38/month. One-time: $36.

I tried the $200/month enterprise tools. They add dashboard views and team features I don't need. The API approach means I own the prompts, the data, and the workflow. If Anthropic changes pricing or I want to test GPT-4o, I change one endpoint URL.

## Where This Breaks Down

The honest limitation: this workflow fails on topics requiring genuine synthesis across disparate fields. When I wrote about the intersection of behavioral economics and DevOps incident response, the outline prompt produced three clean but separate sections. The insight — that blameless postmortems work because they exploit the same cognitive bias mitigation as pre-mortems in decision theory — required me to see the connection myself. The model treated them as separate evidence buckets.

For synthesis-heavy work, I now use a different approach: I feed the model my own rough notes and ask it to find contradictions or gaps. But that's a separate workflow, not a chained step.

## The Metric That Matters

I track one number: **minutes from blank page to publishable draft**.

Old chained system: 67 minutes average.
Current system: 22 minutes average.
Manual writing (no AI): 45 minutes average.

The 23-minute savings compounds. At three articles per week, that's roughly 60 hours per year returned to higher-value work — or to not working.

## What I'd Tell My Past Self

Don't build workflows. Build prompt templates. Version them like code. Test them against real outputs. Delete the ones that don't consistently produce usable results in one shot.

And never chain. The debugging time alone will eat every efficiency gain you think you're getting.
