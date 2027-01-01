# Freelancing with AI agents

# I Freelance Using AI Agents—Here Is My Setup

The first time I billed a client for work an AI agent did, I felt like I was cheating. I had spent a weekend wiring together a script that read a list of websites, pulled public pricing pages, and wrote personalized outreach lines. The client paid me a flat fee as if I had done the research manually. That gap between effort and billing is why I now build agents into almost every freelance project I take.

## What I mean by “agent”

To me, an agent is not just a chat window. It is a loop: the model makes a plan, calls a tool, looks at the result, and decides what to do next. I use it for tasks that have clear inputs and outputs but used to take hours of clicking and copying.

My stack stays simple:

- An LLM API (I switch between providers based on cost and speed)
- A vector database for client context and past work
- A workflow orchestrator (n8n or Make for no-code pieces; Python scripts when I need more control)
- A headless browser for scraping public pages when the client does not provide an export

I do not recommend starting with a custom-coded framework. Start with the orchestrator and one API call. Add complexity only after the first agent makes money.

## The service I sell with agents

My most repeatable offer is B2B lead research and first-draft outreach. Here is the exact flow I use now:

1. The client sends me a CSV of target domains, usually between 50 and 200 rows.
2. My agent visits each public homepage and pricing page, extracts the tech stack mentions, hiring signals, and recent blog topics, and saves them to a spreadsheet.
3. A second pass writes three outreach variations per lead, using the client’s value proposition and the extracted signals.
4. I review every row, delete the ones that are off-brand, and deliver a Google Sheet with the research and drafts.

For a list of 100 leads, the agent handles the first three steps in about twenty minutes. My review takes forty-five minutes. When I did this manually, the same job took six to eight hours. I still charge a flat project fee based on the value to the client, not on my hours, so the efficiency gain stays with me.

## Pricing and client communication

I do not bill hourly for agent-assisted work. Hourly billing punishes you for getting faster. Instead, I price by the deliverable: a researched list of 100 leads, a set of ten SEO briefs, or a month of social media drafts.

When talking to clients, I say I use “automation tools to speed up research and drafting.” I do not hide it, but I also do not lead with “AI agents.” Clients care about the output and the deadline, not the stack. If a client asks whether a human wrote something, I am honest: the agent wrote the draft, and I edited it.

## The honest limitation

Agents are brittle. A website changes its layout, an API key expires, or the model starts refusing a prompt it used to accept, and the whole pipeline stops. I have lost entire mornings debugging a scraper that broke because a target site added a cookie banner. For small, one-off jobs, the time spent building and fixing the agent can cost more than just doing the work by hand. I only deploy agents for repeatable services I expect to run at least five to ten times.

## Getting started without overbuilding

If you want to add agents to your freelance work, pick one task you already do for clients that meets three conditions: it happens on a schedule, it follows rules you can explain, and the output is easy to verify. Build the smallest version that handles that task, run it alongside your manual process
