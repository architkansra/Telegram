# Freelancing with AI agents

# How I Freelance Using AI Agents

I billed $2,400 for a lead-generation project that required six hours of active work from me. Everything else was handled by a pipeline of AI agents I built once and reused across three different clients.

By "agents," I mean systems that don’t just chat. They plan steps, use external tools, check their own output, and correct course when something fails. For my freelance business, that meant moving away from selling hours and selling completed work instead.

## My stack

I run everything on a small set of tools I pay for out of pocket:

- **CrewAI** or **LangGraph** for orchestrating multiple agents with defined roles
- **Browserbase** (or Apify) for headless browser automation and scraping
- **Make.com** for gluing apps together when I don’t want to write custom API code
- **Supabase** for storing leads, job posts, and client briefs
- **GPT-4o** or **Claude** as the underlying model, depending on which handles the task better
- **Resend** for sending email from verified domains

Total monthly tooling cost: roughly $40 to $70.

## A concrete workflow

Here is the exact pipeline I use for outbound lead generation, one of my most repeatable freelance offers.

**Step 1: Discovery agent.**  
I give it a search query and a set of filters—B2B service firms with 10 to 50 employees, located in North America, using a specific tech stack. The agent browses directories, extracts company names and websites, and writes them to a Supabase table.

**Step 2: Enrichment agent.**  
For each company, a second agent visits the website, reads the About and Services pages, and summarizes what they do, who the buyer probably is, and whether they look like they have budget for my service.

**Step 3: Drafting agent.**  
A third agent writes a short, personalized outreach email based on the enrichment summary. It references one specific detail from the company’s site so it doesn’t look like a mail merge.

**Step 4: Human gate.**  
I review every draft. I change the subject line about half the time. I hit send.

From 200 scraped companies, I usually get 40 to 60 usable leads. At a 4 percent reply rate, that is roughly two conversations. One of those conversations typically turns into a project worth $1,500 to $3,000.

## How I price it

I do not charge by the hour. I charge per delivery: a list of 100 qualified leads with drafted outreach, or a set of five customized proposals, or a content brief package. The client pays for the outcome, not for the time the agent spends running.

Because the marginal cost of running the pipeline again is mostly API fees, my effective hourly rate climbs sharply after the first build. The first time I built this workflow, it took me about 12 hours spread across two weekends. The second time, for a different niche, it took three hours.

## The honest limitation

Agents break. A website changes its navigation, a selector stops working, or the model invents a phone number that does not exist. I cannot hand a client raw agent output and walk away. Every lead list, every email draft, and every proposal gets a human QA pass before it leaves my inbox. This is not passive income. It is leverage, but it still requires me to be the editor-in-chief.

## How to start

Pick one repetitive task you already do for clients. Examples: researching prospects, summarizing discovery calls, formatting case studies, or drafting social posts from long-form content.

Record yourself doing it once.
