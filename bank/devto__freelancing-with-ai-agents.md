# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Hiring a Team

I used to turn down data cleanup projects because they paid too little for the hours they required. A client would send me a spreadsheet of 800 vendor contacts with missing phone numbers, wrong time zones, and duplicate names. Manually fixing it would take two days. I couldn’t charge enough to make it worth my time, so I passed.

Now I run those same files through an agent workflow I built myself. I deliver the cleaned list in under an hour, charge a flat project fee, and keep the margin.

Here is how I do it, what I charge, and where it breaks down.

## What I mean by “agent”

An agent is not just a chatbot. It is a language model wrapped in a loop that can call tools, check its own output, and retry when something fails. I use Python to glue everything together. My typical stack looks like this:

- **Language model API:** Anthropic or OpenAI, depending on which model handles the client’s task better.
- **Orchestration:** LangChain or CrewAI. I pick whichever fits the task; for linear workflows I write my own loop instead of importing a framework.
- **Vector database:** pgvector or Chroma, used when the agent needs to reference a client’s style guide, past invoices, or product catalog.
- **Deployment:** Railway or DigitalOcean App Platform. I run the agent as a background worker, not a website.
- **Authentication:** OAuth or API keys stored in environment variables, never committed to git.

I do not sell clients on “AI.” I sell them on a deliverable: a cleaned CRM, a categorized lead list, or a set of product descriptions. The agent is invisible infrastructure.

## A real project: enriching 1,200 product rows

A skincare brand hired me to fix their product feed. Each row had a name, a raw ingredient list, and a category, but the descriptions were missing, the categories were inconsistent, and the ingredient lists needed to be checked against a banned-substances document.

If I had done this manually, it would have taken about 30 hours. I quoted $2,400 for the project, which was below my normal day rate but still profitable because of the automation.

Here is the agent flow I built:

1. **Ingest.** I uploaded the CSV and the brand’s banned-ingredients PDF to a local folder.
2. **Parse.** The agent read each row, extracted the ingredient list, and compared every item against the banned list using semantic matching, not just exact string matching.
3. **Classify.** It assigned each product to one of the brand’s five official categories based on the product name and ingredients.
4. **Write.** It generated a 40–60 word description following the brand’s voice guide, which I had loaded into the vector database.
5. **Validate.** A second pass flagged any row where the confidence score was below 0.85 or where a banned ingredient was detected.
6. **Export.** It wrote a new CSV with the cleaned data and a separate flagged-rows report.

The agent processed all 1,200 rows in about 18 minutes. I reviewed the flagged report—roughly 60 rows—and manually corrected 12 of them. Total hands-on time: four hours to build and test, one hour to review. I delivered in two days and charged the flat $2,400.

## Pricing and positioning

I price by outcome, not by hour. If a task saves a client 40 hours of manual work, I charge a portion of that value, not my hourly rate multiplied by the four hours I actually spent.

My typical project range is:

- **Simple enrichment or categorization:**
