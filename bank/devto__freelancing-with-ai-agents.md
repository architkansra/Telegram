# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client project I ran through an AI agent was a content audit for a SaaS company. I had three days to review 120 help-center articles, flag outdated instructions, and rewrite the worst ones. Doing it manually would have eaten my entire week. Instead, I set up a small agent system that pulled each article, compared it against the current product documentation, and produced a rewrite draft with a confidence score. I reviewed and approved every output. The client paid $4,500. I finished in about ten hours.

That project changed how I price and deliver freelance work. I do not sell “AI content.” I sell outcomes—audits, migrations, data cleanups, first drafts—and I use agents to handle the repeatable execution while I handle the judgment, client communication, and final quality control.

## What I mean by an agent

An agent is not just a chatbot. It is a system that can plan steps, call external tools, and review its own work before handing anything to me. My typical agent setup has three roles:

1. **Research agent** – pulls data from an API, a CSV export, or a help-desk knowledge base.
2. **Drafting agent** – turns that data into a document, email, or code snippet using a template I approve.
3. **Review agent** – checks the draft against rules I set (brand terms, forbidden claims, formatting) and flags anything it cannot verify.

I orchestrate them with Python and LangChain, store reference material in Chroma, and trigger runs through n8n. The large-language model calls go through Anthropic’s API, but the logic is mine.

## My workflow, step by step

**Step 1: Discovery call (human only)**  
I talk to the client about the actual problem. If they cannot describe the input, the output, and the acceptance criteria, I do not build an agent. I take notes in Notion and turn them into a spec.

**Step 2: Build the pipeline (developer time)**  
I write a script that:
- loads the source data,
- chunks it if it is too large for one context window,
- sends each chunk to the drafting agent with my system prompt,
- passes the result to the review agent,
- saves anything flagged to a spreadsheet for my manual review.

This step takes anywhere from two to eight hours depending on the complexity. I bill it as setup.

**Step 3: Pilot run (shared time)**  
I run the agent on 10 percent of the data. I read every output. If the review agent is too strict, I loosen the rules. If it is too loose, I tighten them. I usually do two or three pilot runs before I trust the system with the full batch.

**Step 4: Full execution (agent time)**  
The agent processes the rest of the data. For a recent product-description project with 500 SKUs, the full run took about forty minutes of compute time. My cost was under $12 in API fees.

**Step 5: Human QA and delivery (human time)**  
I review the flagged items and spot-check the rest. Then I deliver the final files, usually as CSV, Markdown, or direct CMS imports, along with a short handover document.

## How I price it

I stopped billing by the hour for agent-based work. If I charge $150 per hour and the agent does in four hours what used to take forty, I earn less for being efficient. That is backward.

Instead, I price by outcome. A help-center audit is a flat project fee. A product-description rewrite is priced per SKU with a minimum engagement. I tell the client what the deliverable is, when it will be ready, and what
