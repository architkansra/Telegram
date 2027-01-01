# Agent pipelines

# How I Build Agent Pipelines for Automated Online Earning

I stopped chasing manual outreach when I realized I could string four agents together and let them run while I slept. An agent pipeline is not one chatbot. It is a sequence of specialized workers, each with one job, passing structured data to the next until a task is finished. I have been running versions of this for online lead generation and offer delivery, and the mechanics do not change whether you read this next month or next year.

## The pipeline I actually use

I run four stages. Each stage is its own agent with a narrow prompt, a defined input, and a defined output.

**Stage 1: Intake.**  
The first agent watches an inbound source—a form submission, a scraped directory, or an API webhook. It extracts name, email, website, and company description, then outputs clean JSON. If a field is missing, it flags the record instead of guessing. I process about 200 records per batch, and this stage takes roughly eight seconds per record.

**Stage 2: Qualification.**  
A second agent scores each lead from 0 to 100 against rules I hard-coded: industry match, estimated company size, whether the website has a contact page, and whether the domain is older than one year. Anything above 75 moves forward. Anything below 40 is discarded. The middle range goes to a spreadsheet for manual review. This keeps my outbound list small enough to stay personal.

**Stage 3: Personalization.**  
For qualified leads, a third agent reads the company website and writes a two-sentence opening line. It is not allowed to invent facts. If it cannot find a specific detail on the site, it falls back to a generic but industry-relevant hook. Output is a short string that plugs into an email template.

**Stage 4: Delivery.**  
The final agent sends the email through an SMTP API, logs the timestamp and message ID to a database, and sets a follow-up reminder four days later. I do not let the pipeline send unlimited messages. I cap it at fifty sends per day per sending domain to protect deliverability.

## The stack behind it

I build the orchestration in Python using an agent framework—LangChain or CrewAI both work, depending on whether I want more control or more built-in task delegation. For memory and lead history, I use a vector database so the pipeline remembers if a lead already replied. The glue between agents is simple: JSON passed through function calls or a task queue. I host everything on a small VPS that costs under ten dollars per month.

If you prefer no-code, the same logic can be replicated in Make.com or Zapier with LLM modules, though you lose some flexibility on complex branching logic.

## One honest limitation

The pipeline is fast, but it is brittle. When a source website changes its HTML structure or a lead submits a form with weird capitalization, the intake agent breaks and the whole chain stalls. I spend more time maintaining parsers and edge-case rules than I do writing copy. For high-ticket offers where one relationship matters more than volume, I still hand the lead to a human closer rather than letting the pipeline send automatically.

## What to build first

Start with two agents, not four. Let one agent qualify inbound leads and a second agent draft a reply. Once that runs without supervision for a month, add a third agent for enrichment or delivery. Adding agents before the first two are stable just creates more failure points to debug at 2 a.m.
