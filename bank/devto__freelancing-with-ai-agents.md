# Freelancing with AI agents

# Freelancing With AI Agents: My Actual Workflow

I charge $120 an hour for freelance automation work. My clients pay for outcomes, not hours, but I still track time because it tells me where the agents are saving me and where they are costing me.

By agent I mean a scripted loop that takes a goal, breaks it into steps, calls tools, and checks its own output without me clicking through every turn. I do not use agents to replace my judgment. I use them to handle the parts of a project that used to eat entire afternoons: scraping directories, formatting spreadsheets, drafting outreach emails, and summarizing long documents.

Here is how I run it.

## The stack I actually use

- **Python** for the agent logic.
- **LangChain or CrewAI** for orchestration. Both let me define roles and tools without hard-coding every branch.
- **Make or Zapier** to move data between apps the agent cannot reach directly.
- **Slack** for agent alerts so I know when something needs human review.
- **GitHub** for version control. Every agent script lives in a repo so I can roll back if a prompt change breaks output.
- **PostgreSQL** for state. Agents need memory between runs, and a simple table tracking job ID, status, and result is enough.

I do not buy expensive "agent platforms." I build small, single-purpose agents and connect them manually.

## A typical client project

Last quarter I built a lead-qualification system for a consultancy. The client had a list of 2,000 potential clients and needed to know which ones were worth contacting.

**Step 1: Intake.** The client sent a Google Sheet with company names and websites. No API access, no clean data.

**Step 2: Research agent.** I wrote an agent that took each domain, checked the homepage and the about page, and answered three questions: Does the company have more than ten employees? Do they mention a specific industry I target? Is there a contact email or form? The agent used a browser tool and wrote results to a row in the spreadsheet.

**Step 3: Enrichment agent.** For companies that passed the first filter, a second agent searched for the founder's name and recent news mentions, then drafted a one-paragraph outreach note.

**Step 4: Human review.** I reviewed every draft before it went out. The agent flagged low-confidence results in red, and I rewrote those manually.

**Step 5: Delivery.** I exported the cleaned list and the draft emails. The client received 340 qualified leads with ready-to-send messages.

Total build time: about 14 hours. Manual equivalent: roughly 60 hours. I billed a flat project fee of $2,800.

## How I price agent work

I quote flat fees based on the outcome, not the hours the agent saves me. If a project normally takes 40 hours manually and the agent cuts it to 10, I still price it closer to the manual value because the client is buying the result, not my labor.

I do charge a setup premium for the first agent because building the loop and writing the evaluation checks takes time. After that, adding similar agents to the same client is faster.

## The honest limitation

Agents fail silently. A research agent might return a plausible-looking email address that bounces, or a summarization agent might drop a key constraint from the client brief. I treat every agent output as a draft until I verify it. The trade-off is that I spend less time creating first drafts and more time auditing them. If you are not comfortable reviewing output line by line, agents will cost you more time than they save.

## What I would tell someone starting

Pick one repetitive task in your freelance work that
