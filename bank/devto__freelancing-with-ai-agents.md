# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Six months ago I was turning down work. Not because I didn't need the money—because I couldn't physically type fast enough to deliver it. My inbox had 47 unread messages from three ongoing clients, and every "quick question" from them meant another hour I didn't have.

Then I built my first agent. Not a chatbot. An agent.

## The Difference That Matters

A chatbot answers questions. An agent executes workflows.

My first agent handles the Monday morning status report for Client A. Every Sunday at 6 PM, it pulls the GitHub commits from the past week, cross-references them against the Jira board, formats everything into their required template, and emails it to the project manager. I review it in three minutes. Before: 90 minutes of copy-pasting and formatting.

That agent saved me 78 hours in its first quarter.

## My Current Agent Stack

I run five agents in production. Here's what each one does:

**Agent 1: Status Reporter** (described above)
- Tools: GitHub API, Jira REST API, Gmail SMTP
- Trigger: Cron (Sundays 18:00)
- Human review: 3 minutes

**Agent 2: Invoice Generator**
- Pulls time entries from Toggl, matches to client rates in a Google Sheet, generates PDFs via PDFMonkey, emails them with payment links
- Runs: 1st and 15th of each month
- Human review: 2 minutes per invoice
- Caught a $2,400 underbilling error in month two

**Agent 3: Scope Change Detector**
- Watches Slack channels for phrases like "quick addition," "while you're at it," "small tweak"
- Creates a Jira ticket with the conversation context, estimates hours based on similar past tickets, pings me for approval
- Prevented 11 scope creeps in 90 days
- False positive rate: ~15% (I delete the ticket, takes 10 seconds)

**Agent 4: Code Review Prep**
- Before I open a PR, this agent runs the linter, checks test coverage delta, summarizes changed files, and drafts the PR description using the team's template
- Runs: On git push to feature branches
- Saves: ~20 minutes per PR
- Limitation: It hallucinates business context about 8% of the time. I rewrite those sections.

**Agent 5: Client Health Monitor**
- Scores each client weekly on: response time to my emails, invoice payment latency, scope change frequency, meeting cancellation rate
- Alerts me when any score drops below threshold
- Gave me two weeks' notice before Client B ghosted—let me pipeline replacement work

## The Stack I Actually Use

No enterprise platforms. No $500/month subscriptions.

- **Runtime**: Python 3.11 on a $6/month DigitalOcean droplet
- **Orchestration**: Prefect (free tier handles 20k flow runs/month)
- **LLM**: GPT-4o-mini via API (~$12/month for all five agents combined)
- **Storage**: PostgreSQL on the same droplet
- **Monitoring**: Uptime Kuma + custom Slack webhooks
- **Secrets**: 1Password CLI injected at runtime

Total infrastructure cost: $18/month.

## Building Your First Agent: The Path I'd Take Again

**Week 1**: Pick one repetitive task you do weekly that follows a pattern. Not "writing proposals"—too much judgment. "Formatting proposals from my template using client data from Airtable." That's a task.

**Week 2**: Write the deterministic parts first. API calls, data transformation, file generation. Test with real data. No LLM yet.

**Week 3**: Add the LLM step only where judgment is needed. My invoice agent uses GPT-4o-mini *only* to write the one-sentence summary line. Everything else is code.

**Week 4**: Add monitoring. If the agent fails silently, it's worse than not having it. I require: success/fail webhook to Slack, log retention for 90 days, and a "last run" dashboard I check monthly.

## The Trade-Off No One Mentions

Agents create a new class of technical debt.

When Client C changes their status report format, I don't just edit a template—I debug a Python script, update the Jira field mapping, redeploy, and verify. That's 45 minutes instead of 5. Multiply by five agents and three clients, and suddenly I'm maintaining software instead of doing billable work.

I budget 4 hours/month for agent maintenance. Last month it took 7. This month it'll be 2. It averages out, but the variance is real.

## What I'd Tell My Past Self

Start with the task that makes you angry every week. The one where you think "a trained monkey could do this." That's your first agent.

Don't build a framework. Build one agent. Hardcode the hell out of it. Get it running in production. Then build the second. Patterns will emerge. *Then* extract common code.

And accept that you're now a part-time DevOps engineer. The hourly rate on agent maintenance is zero. But the leverage on the other 60% of your time? That's where the money lives.
