# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Trading Hours for Dollars

I stopped billing by the hour for a specific kind of client work after I built a small team of AI agents to handle the repetitive parts. The first time I did it, I charged a flat fee of $2,400 for a lead-generation workflow that took me six hours to set up and thirty minutes to maintain each month. The client paid for the outcome, not my typing speed.

That is the shift. AI agents let me sell results instead of time.

## What I mean by AI agents

An agent is not just a chatbot. It is an autonomous loop: it plans steps, calls tools, checks its own output, and corrects course until a task is finished. I use agents to move data between applications, draft outreach messages, summarize research, and format final deliverables before I review them.

## My stack

I work with three layers:

- **Orchestration:** CrewAI, configured with sequential and hierarchical processes
- **Model layer:** OpenAI's API, using a mid-tier model for reasoning and a smaller model for simple classification
- **Client tools:** Slack API, Notion API, Gmail API, and Google Sheets API

I keep the stack small. Every new integration adds maintenance, and maintenance eats the profit margin on a flat-fee project.

## A real project walkthrough

A marketing consultant hired me to build a prospecting pipeline. The client had a list of 500 target companies and needed personalized outreach emails, LinkedIn connection notes, and a tracker showing which prospects had been contacted.

Here is how I built it:

1. **Map the workflow.** I drew the process on paper: find company description → draft email → draft LinkedIn note → log to spreadsheet → send for approval.
2. **Assign agents.** I created three agents: a researcher that pulled company summaries from public pages, a writer that generated email and LinkedIn variants, and a reviewer that checked tone and spam-trigger words.
3. **Set tool permissions.** The researcher could read URLs and write to Notion. The writer could only draft text. The reviewer could flag issues but could not send anything.
4. **Add a human gate.** Every draft went to a Notion database with a status field. I reviewed each one before the client ever saw it. This took about fifteen minutes per hundred prospects.
5. **Deliver and document.** I handed over a Notion workspace, a short Loom video showing how to run the workflow, and a Slack channel for two weeks of support.

Total build time: six hours. Flat fee: $2,400. Effective hourly rate: $400. The client received 500 personalized drafts in two days, which would have taken a virtual assistant two weeks.

## How I price agent-based work

I use value-based pricing for the build and a small monthly retainer for maintenance.

- **Build fee:** Based on the complexity of the workflow and the money it saves the client. My range is $1,500 to $5,000 per workflow.
- **Maintenance retainer:** $300 to $800 per month, covering API cost overruns, prompt tuning, and tool connection fixes.
- **API costs:** I bill these separately or include a capped monthly allowance. A typical agent workflow costs me between $15 and $60 per month in API tokens, depending on volume.

I never price by the hour anymore. If an agent does in ten minutes what used to take ten hours, hourly billing punishes me for being efficient.

## The honest limitation

Agents drift. A prompt that works perfectly in January can fail in March because a website changed its layout, an API updated its response format, or the model started refusing a specific type of request
