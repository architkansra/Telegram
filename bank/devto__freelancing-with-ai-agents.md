# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

The first time I let an AI agent handle a client’s lead list, it scraped 400 web pages in 20 minutes and got 37 of them wrong. I still billed the client for five hours of work, but I only spent 45 minutes reviewing the output. That project taught me the core rule of freelancing with agents: you are not selling the agent’s output. You are selling your judgment over the agent’s output.

Here is how I actually use AI agents in client work, what I charge, and where the system breaks down.

## What I mean by “agent”

A chatbot answers questions. An agent takes actions. In my freelance work, an agent is a system that can navigate a website, read a PDF, write code to a file, or send an email without me clicking every button. I do not use agents to replace client communication or strategy. I use them for the repeatable, rules-based parts of a project that used to eat my afternoons.

## The three agent patterns I use

I keep it simple. Every freelance project I take on gets sorted into one of three buckets.

**Browser agents for data collection**
When a client needs contact information, pricing tables, or product listings from dozens of websites, I use a headless browser agent. I give it a starting URL and a set of extraction rules—usually “find the pricing page, capture the tier names and monthly costs, save to CSV.” The agent clicks through pagination, handles cookie banners, and dumps a spreadsheet. I then spend an hour spot-checking rows against the live sites.

**Coding agents for boilerplate**
For small web projects, I use a coding agent to generate the initial file structure, database schema, and API routes. I prompt it with the tech stack and the feature list, review the generated code in my editor, and then write the custom business logic myself. The agent handles authentication scaffolding and form validation; I handle the parts that actually differentiate the client’s product.

**Document agents for research**
When a client hands me a 60-page contract, a set of regulatory documents, or a pile of customer interviews, I use a document agent to extract key clauses, summarize themes, and flag inconsistencies. I never send the agent’s summary directly to the client. I use it as a first pass, then read the original documents myself before I sign off.

## A real project breakdown

Last quarter, a client hired me to build a competitor monitoring dashboard. The brief was straightforward: track five competitors’ pricing pages and alert the client when prices changed.

Without an agent, this would have been a manual checking job. I would have visited five websites twice a week, copied prices into a spreadsheet, and emailed the client. That is roughly four hours of work per month, billed at my usual rate.

Instead, I set up a browser agent to visit those five pages every morning, capture the pricing tables, and write changes to a Google Sheet. I spent three hours configuring the agent and writing the alert logic. The monthly maintenance dropped to 20 minutes of reviewing the sheet for false positives—usually caused by a competitor changing their page layout.

I billed the project as a flat $1,200 build plus a $150 monthly maintenance fee. The client paid for the outcome, not my hours. My effective hourly rate on the build was roughly $400, and the maintenance is nearly pure margin because the agent does the work while I sleep.

## My honest limitation

Agents break when interfaces change. A competitor adds a CAPTCHA, a website redesigns its navigation, or a PDF uses non-standard encoding, and the agent returns garbage or stops entirely. I have lost entire mornings debugging why an agent suddenly started capturing “undefined
