# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Honest Trade-Off

I spent six hours manually copying lead data from a directory into a spreadsheet before I built my first agent to do it. That was the moment I stopped treating AI as a chatbot and started treating it as a junior employee I could delegate to.

Here is how I run freelance projects with AI agents, what I charge, and where the system still needs me.

## What I mean by an agent

I define an agent as a script that takes a goal, breaks it into steps, uses tools to complete those steps, and reports back without me clicking through every action. It is not just a prompt in a chat window. It is code that calls an LLM, reads a website, writes to a database, and loops until the task is done.

## My stack

I keep the stack boring so it does not break under me.

- **Language:** Python
- **Browser automation:** Playwright
- **LLM interface:** OpenAI or Anthropic API, depending on which model handles the task better
- **Memory:** pgvector or Pinecone for storing context between runs
- **Orchestration:** A simple cron job or n8n workflow to trigger the agent on a schedule

I do not use low-code agent builders for client work. I write the scripts myself so I can debug them when a website changes its markup or an API returns an error.

## A real project example

A client needed contact information for 500 businesses in a specific industry. Doing it by hand would have taken two days. I built an agent that:

1. Reads a list of target URLs from a CSV.
2. Opens each page with Playwright.
3. Extracts the email, phone number, and decision-maker name using an LLM.
4. Writes the results to a Google Sheet.
5. Flags any page it cannot parse for manual review.

The agent processed the list in 45 minutes. I spent two hours reviewing the flagged rows and formatting the final delivery. Total billable time: three hours. I charged a flat project fee of $1,200 based on the value of the data, not on my hours.

## How I price agent-based freelance work

I do not charge hourly for agent work. If I did, I would earn less the faster the agent runs. Instead, I price in three parts:

- **Build fee:** A flat rate for writing and testing the agent. This covers my development time.
- **Run fee:** A per-execution or per-record cost that covers API usage and compute.
- **Maintenance retainer:** A monthly fee to monitor the agent, update selectors when sites change, and handle edge cases.

For a standard lead-generation agent, my build fee usually starts at $800, with a $150 monthly retainer. Clients pay for the outcome, not for me to watch a browser scroll.

## Getting started: four steps

1. **Pick a repetitive task.** It must have clear inputs and outputs. Lead research, content auditing, and invoice parsing work well. Creative strategy does not.
2. **Map the steps manually.** Do the task once by hand and write down every click, copy-paste, and decision point.
3. **Automate one step at a time.** Start with the data extraction, then add navigation, then add the write-back to a spreadsheet or CRM.
4. **Add a human checkpoint.** Never let an agent send emails or charge credit cards without a person approving the output first.

## The honest limitation

Agents are not set-and-forget. They break when a website changes its layout, when an API rate limit kicks in, or when the LLM misreads a table. I spend roughly 20 percent of my time maintaining agents I have already deployed.
