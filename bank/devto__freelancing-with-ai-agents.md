# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I was skeptical the first time I let an agent write a client deliverable without me drafting it first. The project was a content audit for a software site. I had three days and a fixed budget. Instead of manually crawling pages, I gave an agent a list of URLs, a rubric, and access to a scraping tool. It returned a spreadsheet with gaps, opportunities, and priority scores. I reviewed it, edited the tone, and delivered it in six hours. The client paid $1,200. That was the moment I stopped treating AI as a writing assistant and started treating it as a junior team member.

## What I actually delegate

I split freelance work into three buckets:

1. Research and data collection
2. First drafts and repetitive production
3. Quality assurance and formatting

I do not delegate client strategy, final sign-off, or relationship management. The agent does the labor; I do the judgment.

## My stack

I run a lightweight stack that costs under $100 per month:

- **n8n** for workflow automation and API connections
- **CrewAI** for multi-agent orchestration
- **Claude via API** for reasoning and long-form writing
- **Supabase** for storing client briefs, project context, and agent outputs
- **Notion** for client delivery and project tracking

If a client needs code, I add GitHub and a Python sandbox. If they need design, I export agent-generated copy into Figma drafts myself.

## A typical project flow

**Step 1: Client intake.** I use a Typeform that feeds directly into Supabase. When a submission arrives, an n8n workflow creates a Notion page and notifies me.

**Step 2: Scoping.** I paste the brief into an agent with instructions to extract deliverables, dependencies, and a timeline. It returns a markdown project plan. I edit it, then send it to the client for approval.

**Step 3: Execution.** For a blog writing project, I run three agents in sequence:
- Agent one researches the topic and compiles source material.
- Agent two writes the first draft based on an outline I approve.
- Agent three checks for factual inconsistencies and formatting errors.

Each agent writes to a separate Supabase table so I can trace where a claim came from.

**Step 4: Review.** I read every line. I change roughly 30 to 40 percent of agent-generated copy. I never send raw agent output to a client.

**Step 5: Delivery.** I move the final document to Notion, tag the client, and archive the agent transcripts in Supabase for future reference.

## Numbers that matter

- A standard 1,500-word article takes me about 90 minutes from brief to delivery, down from four hours when I did it manually.
- I typically run three to five agent projects per month alongside my solo work.
- My effective hourly rate on agent-assisted projects is roughly double my manual rate because I bill per project, not per hour.
- I spend about 15 minutes per project debugging agent failures, usually API timeouts or malformed JSON.

## The honest trade-off

Agents hallucinate. They will invent statistics, misattribute quotes, and confidently summarize a source they never read. I treat every agent output as untrusted until I verify it. The time I save on production I spend on verification. If you are not comfortable editing aggressively and taking responsibility for errors, this workflow will cost you clients.

## When not to use agents

I turn agents off for high-stakes creative work, legal or medical content, and anything where a client explicitly asks for human-only production. I also avoid using them for the first two weeks of a new client relationship. Trust comes before automation.

Freel
