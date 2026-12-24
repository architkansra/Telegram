# Freelancing with AI agents

# Freelancing With AI Agents: My Actual Workflow

I started using AI agents to handle the repetitive parts of client work. Not to replace my judgment, but to take over the tasks that used to eat my afternoons: scraping competitor pages, summarizing research, drafting first-pass outlines, and formatting deliverables. Here is how I run it, what I charge, and where it still breaks.

## What I mean by an agent

To me, an agent is not just a chatbot. It is a large language model connected to tools, given a specific goal, and allowed to loop until the task is done. If the first output is wrong, the agent can call a tool, read the result, and try again without me clicking "regenerate" every five minutes.

## My stack

I run a small stack on my laptop and a cheap VPS:

- **Orchestration:** CrewAI
- **Language models:** A mix of a local model through Ollama and a cloud API for complex reasoning
- **Browser automation:** Playwright
- **Vector storage:** ChromaDB
- **Client delivery:** GitHub, Google Docs, and email

The stack costs me under fifty dollars a month in API tokens and hosting. That is cheaper than hiring a virtual assistant for a single project.

## A typical project flow

A client hires me to produce a market analysis report on a specific software category. Without agents, this used to take me three full days. With agents, it takes me about six hours of human time spread across two days.

**Step 1: Define the crew**

I create three agents:

1. **Research agent** – searches the web, reads documentation, and saves findings to a shared memory.
2. **Writing agent** – drafts the report sections based on the research notes.
3. **Review agent** – checks the draft against the client's brief and flags missing data or unsupported claims.

**Step 2: Feed the brief**

I paste the client's requirements into a task file and include constraints like word count, tone, and required sections. I also paste any existing materials the client provided.

**Step 3: Run the research pass**

The research agent uses Playwright to visit competitor websites, pricing pages, and public changelogs. It dumps raw text into ChromaDB. I spot-check three or four URLs to make sure it is not hallucinating features that do not exist.

**Step 4: Draft and review**

The writing agent pulls from the vector store and produces a first draft. The review agent compares the draft to the brief and returns a list of fixes. I usually accept about 70 percent of the review agent's suggestions and rewrite the rest myself.

**Step 5: Delivery**

I export the final document to Google Docs, add a short cover note, and send it to the client. I never send agent output directly to a client without reading it first.

## Numbers that matter

- **Time saved:** Roughly 60 percent on research-heavy projects.
- **Projects per month:** I went from four to six concurrent clients without increasing my weekly hours.
- **Hourly effective rate:** Because I bill per project, the agent work effectively raises my rate by about 40 percent on research-intensive deliverables.
- **Error rate:** I still find factual mistakes in about one out of every five agent drafts. That is why human review is non-negotiable.

## The honest limitation

Agents are confident liars. They will invent a competitor's pricing tier, misquote a documentation page, or cite a feature that was deprecated two years ago. The trade-off is speed versus trust. I gain time, but I must spend that time verifying everything the agent produces. If you are not willing to read every output carefully, you will deliver garbage to clients and lose repeat business.

## What I would not
