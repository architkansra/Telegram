# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing by building AI agents that handle repetitive client tasks, and I’ve refined the process into a repeatable system that works without any reliance on current events or seasonal trends.

## Define the service scope

I focus on three core services: content generation, data extraction, and workflow automation. For each service I list the exact deliverables, the tools I use, and the pricing model. For example, a content package includes a 1,200‑word blog post, SEO metadata, and two rounds of revisions, priced at $45 per hour with a minimum of four hours.

## Set up the technical stack

- **Programming language:** Python 3.11  
- **Agent framework:** LangChain with the OpenAI API (gpt‑4o) for reasoning and the Anthropic API (claude‑2) for summarization.  
- **Orchestration:** A custom Docker container that runs the agent loop 24/7, handling up to 2,000 API calls per workflow.  
- **Version control:** GitHub repository with a branch per client, tagged with semantic version numbers (e.g., v1.3.0).  
- **Project management:** Notion workspace with a table that tracks 15 active client projects, each row showing status, estimated hours, and invoicing date.  
- **Communication:** Slack integration that logs each interaction and automatically creates a daily summary in a private channel.

## Build the agent prompts

I craft prompts that are explicit about format, length, and tone. For a blog post, the prompt includes:

1. “Write a 1,200‑word article in a conversational tone.”  
2. “Include an H1 heading, three sub‑headings, and a concluding paragraph.”  
3. “Cite at least two reputable sources using APA style.”  

I test each prompt with a sample input and verify the output against a checklist before delivering to the client. This reduces rework from an average of 30 % to under 5 %.

## Integrate external tools

When a client requests data extraction, I chain the agent with a web‑scraping tool (Selenium) and a CSV parser (pandas). The agent decides whether to use the scraper or a public API based on the request’s complexity. In one month I processed 3,400 data rows across 12 clients, each row taking an average of 12 seconds to clean and format.

## Price and invoice

I calculate my hourly rate by dividing my target annual income by the number of billable hours I estimate I can work. For a target of $80,000 per year and assuming 1,600 billable hours, my rate is $50 per hour. I use a simple spreadsheet that multiplies hours logged (tracked automatically by the Docker logs) by the rate, then adds a 10 % tax buffer. Invoices are generated as PDFs via a Python script that pulls data from the Notion table and emails them through SendGrid.

## Market the services

I list my offerings on three platforms: Upwork, Toptal, and a personal website built with Hugo. The website includes a case study page that shows a before‑and‑after metric: a blog post’s average reading time dropped from 6 minutes to 4 minutes after AI‑generated restructuring, and the client’s organic traffic increased by 18 % within two months. I never mention the time frame, only the measurable outcome.

## Manage workflow and quality

I run a daily sanity check that reviews the last 10 outputs for consistency. If an output fails the check, I flag it for manual revision. This process
