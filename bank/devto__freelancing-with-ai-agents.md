# Freelancing with AI agents

# Freelancing With AI Agents: My Client Workflow

I started using AI agents to handle repeatable freelance work because I kept quoting flat fees for projects that involved the same manual steps every time. An agent, in my setup, is software that receives a goal, breaks it into steps, and executes those steps using tools like a web browser, a spreadsheet, or an API. It does not just chat; it acts.

Here is how I run it.

## The stack I use

I build agents with LangGraph because it gives me explicit control over loops and human approval points. For browser work I use Playwright. I connect triggers and data movement with n8n. Clients communicate through Slack and email, and I send invoices through Stripe.

I do not hand clients a raw chatbot. I hand them a small service that runs on a schedule or on demand, with me as the reviewer before anything reaches the client.

## How a project moves

First, I scope the work on a discovery call. I separate tasks into two buckets: agent-led and human-led. Agent-led tasks are rules-based and repetitive, such as building prospect lists, scraping public directories, drafting status reports, or reconciling line items in a CSV. Human-led tasks include strategy, final copy approval, and anything that requires a signature or legal responsibility.

Next, I build the agent in a sandbox. I give it three tools maximum for the first version. More tools mean more failure modes. I run it against dummy data until it produces the correct output five times in a row.

Then I add a human-in-the-loop step. The agent drafts the output, saves it to a shared folder, and pings me in Slack. I review it, edit if needed, and forward it to the client. The client never sees unvetted agent output.

Finally, I document the handoff. I record a short video showing where the agent lives, what triggers it, and what to do if it stops. I charge a separate line item for that documentation.

## Pricing and numbers

I charge $800 to $2,500 to build a single agent workflow, depending on tool complexity. I add $150 to $400 per month for maintenance, which covers API cost monitoring, selector changes on websites the agent scrapes, and prompt tuning.

One agent typically handles 60 to 80 percent of the repetitive labor in a project. Across three active clients, I spend about five hours per week reviewing agent outputs. The rest of my time goes to client calls and building new workflows.

## The honest limitation

Agents fail silently. A website changes a class name, an API returns an unexpected field, or the agent gets stuck in a loop, and it will keep running until I check the logs. I once billed a client for a week of "completed" lead enrichment before realizing the agent had been writing "N/A" into every email column. Now I set a hard rule: if an agent runs unattended for more than twenty-four hours, I review the logs regardless of whether anything looked wrong.

## What I tell new clients

I do not sell them on AI. I sell them on outcome and turnaround time. If the agent cuts a ten-hour task down to thirty minutes of review, the client pays for the result, not the hours saved. I also make it clear in the contract that I am responsible for final quality, not the software.

If you are freelancing, start with one boring task you have done at least three times for different clients. Turn that into an agent. Everything else follows from there.
