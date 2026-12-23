# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Works After 18 Months

I started using AI agents in my freelance workflow out of frustration, not curiosity. A client wanted a 40-page technical audit delivered in six days. I had done audits before, but the research phase alone usually ate 25 hours. I tried chaining a retrieval agent against the client's codebase documentation and a summarization agent for the compliance section. The audit shipped on day five. That was the moment I stopped treating AI as a chat box and started treating it as a junior contractor with a narrow job description.

Since then I've delivered 30-plus client projects using agent-based workflows. Here is what survives contact with reality.

## What I Mean by "Agent" (and What I Don't)

I do not mean AutoGPT-style autonomous loops that run for hours and produce nonsense. In my practice, an agent is a single-purpose LLM pipeline with a defined input, a defined output, and a human checkpoint in between. Three shapes show up in my work:

- **Research agents**: given a URL list or repo, extract structured facts into a schema I define.
- **Drafting agents**: given structured facts plus a template, produce a first-pass document.
- **QA agents**: given a deliverable plus a checklist, flag deviations.

Each agent does one job. I chain them manually because I want to inspect the intermediate output. The "magic" is not autonomy. It is removing the boring middle steps between my judgment calls.

## My Stack

Nothing exotic. The boring part is the point.

- **Cursor / Claude Code** for code-heavy work. I treat these as pair programmers, not authors. They write the scaffold; I write the invariants.
- **n8n** self-hosted for glue. Every agent is a workflow with HTTP nodes, a prompt node, and a Slack notification on completion. n8n over Zapier because I need conditional branches and loops.
- **Anthropic and OpenAI APIs** directly. I keep both keys because model performance varies by task type. Claude Sonnet handles long-context document work; GPT-4o handles structured extraction with strict JSON.
- **Notion** as the client-facing deliverable surface. Agents write to a database; I review and publish.

Total monthly tooling cost: about $140. I bill it into project quotes as a 4% line item most clients never question.

## A Real Workflow With Numbers

Last quarter I built a competitive intelligence package for a B2B SaaS client. Scope: analyze 12 competitors, pricing pages, changelog, and public job postings. Deliverable: a 25-slide deck plus a spreadsheet.

Manual estimate: 38 hours. I quoted 30 and delivered in 22.

Breakdown:

1. **Scraping (3 hours, mostly me)**: I wrote a Playwright script to pull pricing pages and changelog feeds. Agents can't reliably scrape; I don't pretend they can.
2. **Extraction agent (45 minutes of my attention)**: n8n workflow fed each page to Claude with a schema prompt. Output: 12 JSON records with pricing tiers, feature lists, and positioning statements. I spot-checked 3 of 12 and found one hallucinated feature. Fixed the prompt, reran. Total agent runtime: 9 minutes.
3. **Synthesis agent (2 hours of my attention)**: Fed all 12 records plus my analysis framework. Produced a first-pass comparison matrix and 8 narrative sections. I rewrote 2 sections entirely and edited the rest. 4 hours.
4. **Deck assembly (3 hours)**: I built slides manually. Agents generate ugly slides. I stopped trying.
5. **QA agent (20 minutes)**: Checked final deck against the spreadsheet for number consistency. Caught one mismatched ARR figure.

Twenty-two hours billed at my rate of $150/hour: $3,300. Without agents, 38 hours would have been $5,700 but I could not have won the project at that price point. The agent workflow let me price competitively and still earn more per hour.

## Pricing: The Part Nobody Talks About

Agents changed my economics in a way I had to think through carefully.

My hourly rate stayed the same. What changed was throughput. I can now take on 4-5 projects per month instead of 2-3. But there is a trap: clients start expecting agent-speed delivery at human-speed scope. I had one client ask for "the same 12-competitor analysis but for 30 competitors, same price." I declined and explained why. The scope grew 2.5x; the price grew 2x. They accepted.

Rule I follow: agent efficiency is my margin, not the client's discount. I share savings only when it wins a competitive bid I would otherwise lose.

## Where It Breaks Down

Here is the honest limitation. Agents are weak at judgment under ambiguity, and freelancing is mostly ambiguity.

Give an agent a clear spec and clean inputs and it performs. Give it a messy Slack thread from a stakeholder who changed their mind twice and it produces confident garbage. I still spend 60% of my billable time on client communication, requirement clarification, and deciding what the deliverable actually should be. No agent touches that.

The second failure mode is silent hallucination in structured output. JSON validates, schema is correct, facts are wrong. My mitigation is adversarial prompts ("list three reasons this extraction might be wrong") plus spot-checking 25% of records. That costs time. It is still cheaper than manual extraction, but it is not zero.

The third failure mode is over-reliance. I caught myself last month drafting a client email with an agent and sending it without reading closely. It referenced a feature the client had explicitly removed. Embarrassing. I now have a personal rule: agents draft, I sign. Every client-facing word goes through my eyes.

## Starting This Week

If you want to try this, do not start by building an agent framework. Start with one workflow.

1. Pick your most repetitive task. For me it was competitor data extraction. Yours might be meeting notes, code review summaries, or proposal drafting.
2. Write the prompt by hand first
