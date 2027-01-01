# Freelancing with AI agents

# Freelancing with AI Agents: My Setup for Client Delivery

I used to spend six hours every Monday copying client briefs into Notion, drafting outlines, and chasing feedback. Now I hand off intake, research, and first drafts to a small team of agents, and I spend my time editing, billing, and actually talking to clients.

I run three agents for each project. The first agent parses the client brief and extracts deliverables, deadlines, and style constraints. The second agent searches a vector database of my past work and relevant public documentation to pull context. The third agent writes a first draft using my saved voice profile. I review the draft, make structural edits, and send it to the client. The whole loop takes about three days instead of ten, and I can manage four active clients instead of two.

## My Stack

I connect the agents through an orchestration framework that watches a webhook. When a client submits a brief through my intake form, the webhook triggers the first agent. I store client style guides and previous projects in a vector database so the research agent can retrieve relevant examples without me hunting through old folders. The drafting agent calls an LLM API with a system prompt that includes the client’s brand voice and the extracted requirements.

Here is the flow I use:

1. Client submits brief via webhook.
2. Intake agent extracts scope, tone, and deadline into a JSON object.
3. Research agent queries the vector database and returns three source summaries.
4. Drafting agent produces a first draft in Markdown.
5. I open the draft, edit for accuracy, and deliver to the client.

I charge $800 per long-form deliverable. API costs and vector database storage run about $120 per month across my client base, which is roughly 15 percent of project revenue on smaller jobs and much less on retainers.

## The Trade-Off

Agents are fast, but they hallucinate specifics. I have caught them inventing client names, misquoting statistics, and flattening a brand’s voice into generic marketing language. I never send agent output to a client without reading it line by line. The time I save on drafting gets spent on fact-checking and voice calibration, which means this setup scales my capacity, but it does not eliminate my involvement.

If you are considering this, start with one agent and one repeatable task. Do not try to automate the client relationship. Automate the paperwork around it, keep the judgment yourself, and price your services based on the outcome you deliver, not the hours you save.
