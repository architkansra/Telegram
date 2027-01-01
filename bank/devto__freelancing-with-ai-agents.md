# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Hiring a Team

I opened a blank document, pasted a client’s list of 400 company URLs, and told my agent to enrich each one with funding stage, tech stack, and a decision-maker email. It came back with 387 clean rows in twenty minutes. I reviewed the output, fixed six bad emails, and sent the file. The client paid $600. The whole engagement took me four hours.

That is the difference between freelancing with AI agents and freelancing without them. An agent is not just a chatbot you prompt once. It is an LLM connected to tools and given a loop: it can search a website, read a PDF, update a spreadsheet, draft an email, and decide whether to repeat or stop based on what it finds. I use it to handle the repetitive middle of client projects so I can charge for outcomes instead of hours.

Here is how I do it, step by step.

## Pick a task with clear inputs and outputs

I do not build agents for vague creative work. I build them for tasks that follow rules but eat time. Good candidates include:

- Lead research and CRM enrichment
- Content repurposing from one blog post into three social formats
- Invoice parsing and data entry
- SEO metadata generation for product catalogs
- Customer support ticket categorization

The task must have a defined start (a file, a URL, a form submission) and a defined end (a spreadsheet row, a draft email, a JSON payload).

## Map the manual workflow first

Before I write any automation, I do the task myself once and write down every click.

Example: A client needed competitor pricing scraped from five websites every month. Manually, I opened each site, found the pricing page, copied the tiers into a Google Sheet, and noted the date. That took about 90 minutes per site.

I mapped it like this:
1. Open URL
2. Locate pricing section
3. Extract plan names and prices
4. Append to sheet
5. Log timestamp

## Build the agent with tools I already use

My stack is simple and boring on purpose:

- **n8n** or **Make** for the visual workflow and triggers
- **OpenAI or Anthropic** as the reasoning model
- **Google Sheets** or **Airtable** as the database
- **Email or Slack** for notifications and approvals

For the competitor pricing agent, the workflow looks like this:

1. A schedule trigger runs the workflow.
2. An HTTP request node fetches the competitor’s pricing page HTML.
3. An LLM node reads the HTML and returns structured JSON: plan name, price, currency, features.
4. A Google Sheets node appends the row.
5. If the LLM confidence score is below 0.8, the workflow pauses and sends me a Slack message to review.

I do not let the agent publish anything directly to the client without my approval. That human-in-the-loop gate is what keeps the work billable and trustworthy.

## Price for the result, not the hour

This is where the economics change. If I charge $100 per hour and the manual task takes 10 hours, I bill $1,000. If I build an agent in 8 hours and it runs in 20 minutes per client, I still bill for the value.

My pricing model for agent-based freelancing:

- **Build fee:** $400–$800 to design and deploy the agent for a specific client task.
- **Monthly maintenance:** $150–$300 per client to monitor runs, fix broken scrapers, and tweak prompts.
- **Per-run fee:** Optional, usually $5–$20 per execution for high
