# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-offs

The first time I let an AI agent draft a client deliverable, I caught it citing a law that does not exist. It sounded authoritative, quoted a nonexistent statute number, and fit perfectly into the document. I had to rewrite the section and add a verification step to every project after that.

I use AI agents as junior researchers and first drafters, not as replacements for my judgment. An agent, in my setup, is a system that plans a task, calls external tools, and iterates on its own output until it meets a condition I set. It is different from a chatbot because it can browse, read local files, and write to a database without me typing every prompt.

Here is how I run it, what I charge, and where it breaks down.

## The stack I actually use

I build most agent workflows in Python. My core stack looks like this:

- **Orchestration:** LangChain or CrewAI, depending on whether I need linear steps or a multi-agent team.
- **Memory and retrieval:** Chroma or Pinecone for storing client documents and past project files.
- **Browser automation:** Playwright for scraping public pages when the client does not provide source material.
- **LLM backend:** Any model with a reliable API and function-calling support.

I keep the stack boring. The value is not in the framework; it is in how tightly I scope the agent’s job.

## A real project example

A B2B client hired me to produce a competitor pricing comparison for a market entry report. In the past, this kind of work took me two full days of manual browsing and note-taking.

I gave the agent a list of 40 competitor URLs and a spreadsheet template. It visited each page, extracted pricing tiers and feature lists, and wrote the results into a CSV. It flagged three pages it could not parse because of anti-bot protection, so I handled those manually.

The agent produced the first draft in about 20 minutes. I spent 45 minutes verifying the numbers against the live pages and another hour writing the analysis and recommendations. Total active time: roughly six hours, including setup. The client paid $1,500. That works out to an effective rate of $250 per hour, which I could not justify if I billed by the hour and did all the research myself.

## My five-step workflow

1. **Scope the task narrowly.**
