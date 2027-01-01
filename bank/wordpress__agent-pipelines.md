# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I used to spend my mornings copying data between spreadsheets, drafting the same emails, and checking affiliate dashboards by hand. The work was repetitive, but the decisions required context—who bought what, which offer converted, where the traffic came from. That context is exactly what made it hard to delegate to a simple script.

I eventually stopped writing one-off automations and started building agent pipelines. Instead of a single bot doing one task, I chain several agents together so the output of one becomes the input of the next. Each agent has a narrow job, a defined output format, and a fallback when it gets stuck.

Here is how I structure mine, and what I learned running them for online income projects.

## What an agent pipeline actually is

An agent pipeline is a sequence of autonomous steps where each step can reason, use tools, and pass structured data downstream. It is not a linear Zapier flow. A regular automation moves data from A to B. An agent pipeline decides *what* data to move, reformats it, and sometimes refuses to move it if the quality is wrong.

My current stack runs on n8n for orchestration, OpenRouter for model access, Pinecone for long-term memory, Google Sheets as the working database, and Stripe for payouts. I write the agent logic in Python where I need custom scraping, and I keep the orchestration visual so I can debug a broken node without rewriting everything.

## A pipeline I run for outreach and monetization

The pipeline I use most often turns raw web data into paid placements. It has six stages:

**1. Scout agent**  
Watches keyword feeds and publication sites for new articles in my niche. It extracts the URL, the author name, and the publication date, then writes a one-sentence summary of the article’s angle. Output goes to a Google Sheet row marked “pending.”

**2. Research agent**  
Opens the flagged URL, scrapes the visible text, and looks for three things: the site’s advertising or guest post guidelines, the editor’s contact page, and any competing products mentioned. It saves the findings as structured JSON attached to that row.

**3. Draft agent**  
Writes a short, specific outreach email. It references the article by title, points to a gap in the coverage, and proposes my product or service as a complement. It does not sound like a template because it pulls real details from the research agent’s JSON.

**4. Approval gate**  
This is the only human step. I review the draft, change one sentence if needed, and click “approve” or “reject.” Nothing goes out without this step.

**5. Sender agent**  
Sends the approved email through an SMTP relay, logs the send time, and sets a reminder for follow-up.

**6. Follow-up agent**  
Checks for replies after five days. If there is no response, it writes a one-line follow-up and queues it for my approval gate.

## Numbers I track

I run roughly 40 to 60 outreach pieces per month through this pipeline. The API token cost stays between $12 and $18 per month because the prompts are short and the models are small. My reply rate sits around 8 to 12 percent, which is higher than when I sent cold emails manually, because the research agent forces personalization.

The maintenance time is about 20 minutes per week. Most of that is clearing the approval queue and fixing one broken scraper when a site changes its layout.

## The honest limitation

I cannot fully remove the approval gate. Agents hallucinate contact names, misread paywalls, and occasionally propose my offer to a site that explicitly says “no solicitation.” I trade volume for accuracy. If I removed the human step, I
