# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I started using AI agents to handle the parts of freelancing I hate: writing proposals, chasing invoices, and summarizing client calls. It did not replace my work. It replaced the administrative drag that used to eat half my week.

An assistant waits for you to prompt it. An agent takes a goal, breaks it into steps, and executes them across tools. That distinction changed how I price and deliver projects.

## My stack

I run the following tools together. None of them require a machine learning degree to operate.

- **Make.com** for workflow orchestration
- **Notion** as my client and project database
- **Gmail** and **Slack** for client communication
- **CrewAI** for multi-step agent tasks like research and drafting
- **Stripe** for invoicing

## How I use agents in my freelance business

### Step 1: Lead research and outreach

When a contact form submission hits my website, a webhook sends the lead details to Make. Make triggers a CrewAI agent that:

1. Searches the company's public website and LinkedIn page.
2. Summarizes their tech stack and likely pain points.
3. Writes a three-sentence, personalized outreach email.
4. Drafts the email in Gmail as a draft, not a sent message.

I review every draft before sending. This cuts my pre-outreach research from roughly 45 minutes per lead to about five minutes. I send more outreach because the blank-page problem is gone, but the voice is still mine.

### Step 2: Project scoping

Clients fill out a short Typeform with their goals, budget, and timeline. When the form submits, an agent:

1. Reads the responses.
2. Compares them against my standard service menu in Notion.
3. Drafts a project scope with deliverables, revision limits, and an estimated timeline.
4. Calculates a price based on my base day rate and a complexity multiplier I defined.

I paste that draft into a Google Doc, adjust the numbers if the client's requirements are unusual, and send it. What used to take two hours of back-and-forth now takes twenty minutes of review.

### Step 3: Delivery and status updates

Every Monday, an agent pulls the week's tasks from Notion, checks which ones are marked complete, and writes a status update for each active client. I paste the updates into Slack or email threads. Clients feel informed without me spending Friday afternoons writing status reports.

### Step 4: Invoicing follow-up

When a Stripe invoice is unpaid after seven days, an agent drafts a polite reminder email and adds a task to my to-do list. I send it manually. I have never lost a client over an automated reminder, but I have saved hours of mental energy tracking who owes what.

## The honest trade-off

Agents are confident when they are wrong. One time, an agent summarized a client's brief and missed a hard deadline hidden in a PDF attachment. I delivered late because I trusted the summary instead of reading the source file myself. Now I treat agent output as a first draft that requires human verification, especially for dates, numbers, and client commitments. The time I save is real, but the final review is non-negotiable.

## What I would tell someone starting out

Pick one repetitive task that makes you procrastinate. Build a single agent workflow for it. Use a draft-and-review model, not full automation, until you trust the output. Once that workflow is boring, add the next one.

Freelancing with agents is not about replacing your judgment. It is about removing the busywork so you can spend more time on the work clients actually pay you for.
