# Freelancing with AI agents

# I Freelance Using AI Agents—Here Is My Actual Workflow

The first client project I ran through an AI agent was a messy spreadsheet of 400 Shopify stores. I needed contact emails, tech stacks, and recent hiring signals for each one. Doing it by hand would have taken two days. I built a simple agent loop instead, delivered the list in four hours, and charged a flat $800.

That project changed how I price freelance work. I no longer sell hours. I sell verified output, and I use agents to handle the repetitive research and drafting that used to eat my schedule.

## What I mean by “agent”

I do not mean a chatbot you prompt once and hope for the best. I mean a program that can take a goal, break it into steps, use tools (search, a browser, a spreadsheet, an API), and loop until the task is done—or until it hits a checkpoint where I review it.

My stack is deliberately boring so it does not break every few months:

- **Language model:** Any API-accessible model with function-calling support
- **Orchestration:** LangChain or CrewAI, depending on whether I need linear steps or a multi-agent debate
- **Browser automation:** Playwright for scraping sites that block simple HTTP requests
- **Storage:** Airtable or Google Sheets as the input/output queue
- **Vector store:** Chroma or Pinecone when I need to remember context across a large client account

If those exact tools change, the pattern stays the same: trigger → research → draft → human review → delivery.

## A repeatable service I sell

The easiest entry point I have found is B2B lead enrichment. A client gives me a list of target companies. I need to find the right decision-maker, verify their email format, summarize what the company does, and write a one-line icebreaker based on their website.

Here is the agent flow I built for that:

1. **Input schema:** Company name, website URL, ideal job title.
2. **Search step:** The agent queries a search API for the company’s domain plus the job title.
3. **Scrape step:** It opens the top two results and pulls text from the About and Team pages.
4. **Extraction step:** It identifies a likely name and email pattern (e.g., first.last@company.com).
5. **Draft step:** It writes a 15-word icebreaker referencing something specific on the site.
6. **Review gate:** The output lands in a spreadsheet with a “Verified” checkbox. I do not send anything to the client until I check it.

Manual, this took me about 12 minutes per lead. With the agent, the first pass takes under two minutes. I spend about 90 seconds verifying each row. On a 200-lead project, that is roughly five hours of work instead of forty.

I charge $1,200 for that project. My effective hourly rate on the delivery side is around $240, and the client still gets a price that feels fair compared to a manual agency.

## How I talk to clients about it

I do not lead with “I use AI agents.” Clients care about the result, not the engine. I say something like:

> “I deliver verified lead lists with custom outreach lines. I automate the research portion so I can turn it around in three days instead of three weeks, and every entry is human-checked before you see it.”

If they ask how, I explain that I use software to gather public information and that I personally review every record. That honesty matters. It also sets the boundary: I am not selling them a black box. I am selling them a filtered, verified dataset.

## The honest limitation

Agents are nondeterministic. Run the same company through the loop twice
