# AI agent workflows

# Building Reliable AI Agent Workflows: A Step-by-Step Framework

I spent three weeks automating a client intake process with an AI agent, only to watch it hallucinate a non-existent API endpoint during the fourth run. That failure taught me the difference between an LLM that chats and an agent workflow that actually executes.

An AI agent workflow is not just a prompt with extra steps. It is a loop where a model decides which tool to call, runs that tool, reads the result, and decides again until a specific condition is met. Without that loop, you have a sophisticated autocomplete. With it, you have software that can browse, calculate, write, and update records on its own.

Here is how I build them, the tools I use, and where they break.

## The four components I always define

Before writing code, I map out four layers. If any layer is missing, the workflow usually fails in production.

**1. The model**
I use a large language model as the decision engine. It does not need to be the largest available. For simple routing and extraction, a smaller, faster model works fine. For reasoning over ambiguous inputs, I use a more capable one. I keep the system prompt under 500 words and focused on one job: "Decide the next tool, or state that the task is complete."

**2. The tools**
I limit each workflow to three to five tools. More than that creates decision paralysis. Examples I have wired into agent loops:
- A web search API (Serper, Tavily, or similar)
- A database query tool (read-only SQL connection)
- An email draft API (Gmail or SendGrid)
- A calculator or code interpreter
- A Slack webhook for notifications

Each tool gets a strict JSON schema and a plain-language description so the model knows exactly when to use it.

**3. Memory**
For short tasks, a simple conversation buffer is enough. For anything that runs across sessions or references past cases, I connect a vector database such as Pinecone, Weaviate, or Chroma. I store summaries, not full transcripts, to keep context under control.

**4. The orchestrator**
This is the loop itself. I have used LangChain, CrewAI, AutoGen, and n8n depending on the team's skill set. The orchestrator handles the sequence: model thinks → calls tool → receives result → model thinks again. It also enforces a hard stop, usually after five iterations, so the agent cannot spin forever.

## A concrete workflow: lead enrichment

Here is a workflow I run regularly. The goal is to turn a company domain into a qualified lead with a draft outreach email.

**Step 1: Trigger**
A new row appears in a Google Sheet with a single column: company domain.

**Step 2: Research agent**
The model receives the domain and calls a search tool to find the company's official website and LinkedIn page. It extracts the company name, industry, and approximate size.

**Step 3: Contact agent**
Using the domain, the model queries an email-finding tool to locate likely decision-makers. It returns two names and email patterns, flagged with confidence scores.

**Step 4: Writer agent**
The model drafts a 120-word email referencing one specific detail from the research step. It is instructed never to invent statistics or product features.

**Step 5: Review agent**
A second model pass checks the draft for hallucinations and tone. If it finds an unverified claim, it sends the task back to the writer with a note. This loop can repeat up to three times.

**Step 6: Output**
The final draft lands as a Gmail draft, not a sent email. A human reviews and sends it.

## Numbers I track

- **Max iterations:** 5 per task. Beyond that, I route to a
