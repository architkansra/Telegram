# Freelancing with AI agents

# Freelancing With AI Agents: My Workhead and the Trade-Offs

I bill clients for outcomes, not hours. To make that math work, I delegate repeatable execution to AI agents while keeping strategy and quality control in my own hands. Here is how the system actually functions, what it costs, and where it breaks down.

## What an agent does in my business

I distinguish between a chatbot and an agent. A chatbot answers a question. An agent takes a goal, breaks it into steps, uses external tools, and produces a deliverable without me clicking through every turn.

My current stack:

- **n8n** for orchestration and triggering workflows
- **OpenAI API** for reasoning and generation
- **Serper** for web search results
- **Pinecone** for storing client context and past work
- **Slack** for agent notifications and approval requests

## A concrete client workflow

I use this for a recurring content retainer. The client pays a flat fee per article. My job is to own the brief and the final publish decision; the agent handles everything in between.

Step 1: The client submits a brief through a Typeform. The form captures topic, target audience, word count, and three competitor URLs.

Step 2: n8n receives the submission and starts the agent run. The agent reads the competitor URLs, extracts their headings and main arguments, and saves the summary to Pinecone under that client’s namespace.

Step 3: The agent writes an outline based on the brief and the competitor research. It posts the outline to a private Slack channel and waits for my reaction.

Step 4: I approve, edit, or reject the outline. If I edit it, I paste my changes back into Slack, and the agent incorporates them.

Step 5: Once approved, the agent writes the full draft, cites sources from the research phase, and formats it as Markdown.

Step 6: I review the draft, make final edits, and upload it to the client’s CMS. The agent never publishes directly.

Time breakdown per article:
- Without agent: roughly 4 hours of my time
- With agent: roughly 45 minutes of my time
- API and tool cost: approximately $1.20 to $2.50 per article, depending on length

## How I price agent-assisted work

I do not charge hourly for these projects. I charge a flat project rate based on the value to the client. If an article is worth $600 to them, I quote $600 regardless of whether I wrote every sentence or supervised an agent that did 80 percent of the drafting.

I tell clients upfront that I use automation tools. I do not disclose every tool in the stack, but I am explicit that a human reviews and approves every deliverable. That disclosure protects me if the agent misses a nuance or cites a source incorrectly.

## The honest limitation

Agents hallucinate. They will invent statistics, misattribute quotes, or confidently summarize a page they never actually loaded. Because of that, I cannot delegate final quality control. The time I save on drafting gets reinvested into verification. If I skip that step, the error rate climbs fast enough to damage client trust, which costs more than any time saved.

## Getting started

If you want to run the same model, start here:

1. Pick one repeatable deliverable you already produce for clients.
2. Map the steps from brief to final file. Circle the steps that are deterministic (research, formatting, first draft) versus judgment-based (strategy, tone, final approval).
3. Build the agent for only the deterministic steps. Use a no-code orchestrator if you are not a developer, or write Python scripts if you are. Keep the human in the loop for the final review
