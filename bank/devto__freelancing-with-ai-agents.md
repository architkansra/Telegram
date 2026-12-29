# Freelancing with AI agents

# Freelancing With AI Agents

I hired my first AI agent to handle client intake while I was asleep. I woke up to a qualified lead, a booked discovery call, and a project folder already created in Notion. I did not write a single onboarding email that week.

That is what changed my freelance business. I do not use AI agents to write my articles or generate fake portfolio pieces. I use them to execute the repetitive, rules-based work that used to eat my billable hours.

Here is the system I run, the tools I pay for, and the one trade-off I cannot ignore.

## What I mean by an AI agent

An AI agent is not just a chatbot. It is a model connected to tools that can take action: send emails, update spreadsheets, book calendar events, post to Slack, open pull requests, and draft invoices. The model decides the next step, calls the tool, reads the result, and repeats until the task is done.

I treat agents like junior subcontractors. They can draft and execute, but I sign off on anything that touches a client or my bank account.

## My stack

I built this on tools that have been stable for years and show no sign of disappearing:

- **Orchestration:** CrewAI and LangGraph. I use CrewAI for sequential workflows (intake → proposal → invoice) and LangGraph when I need loops and conditional branching.
- **Models:** Anthropic Claude for writing and reasoning, OpenAI GPT for code-related tasks.
- **Communication:** Slack for agent notifications, Gmail for client email.
- **Scheduling:** Calendly for booking, Google Calendar for availability checks.
- **Payments:** Stripe for invoices and payment links.
- **Project tracking:** Notion for client files and task boards.
- **Code hosting:** GitHub for repositories and pull requests.
- **Forms:** Tally for client intake forms.

Total monthly tool spend: roughly $120 to $180, depending on API usage.

## A concrete workflow: client onboarding

This is the agent I trust the most because it follows a strict script.

**Step 1: Trigger.** A potential client submits a Tally form with their project type, budget, timeline, and contact details.

**Step 2: Qualification.** The agent reads the submission and checks it against my rules:
- Minimum budget: $1,500
- Minimum timeline: two weeks
- No work in industries I exclude

If the lead fails any rule, the agent sends a polite decline email and logs the reason in Notion. I never see it.

**Step 3: Booking.** If the lead passes, the agent checks my Google Calendar, sends a Calendly link with available slots, and creates a Notion page titled “[Client] – Discovery.” It also adds a task to my Slack channel so I know a call is booked.

**Step 4: Post-call.** After the call, I move the lead to “proposal” in Notion. The agent drafts the proposal based on a template I maintain, pulls in line items from a pricing sheet, and emails it to the client with a Stripe payment link for the deposit.

**Step 5: Kickoff.** Once the deposit clears in Stripe, the agent creates a GitHub repository, adds me as an admin, posts a welcome message in a dedicated Slack channel, and updates the Notion page to “active.”

I used to spend five to six hours a week on this admin. Now I spend about forty-five minutes, mostly reviewing the agent’s draft proposal before it goes out.

## A second workflow: development support

For client coding work, I use a smaller agent to handle boilerplate.

When I start a new feature, the agent:
1. Reads the existing repository structure.
