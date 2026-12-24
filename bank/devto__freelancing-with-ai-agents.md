# Freelancing with AI agents

# I Let AI Agents Handle My Freelance Admin—Here’s My Setup

I used to spend Friday afternoons copying client emails into a spreadsheet, drafting proposals, and chasing invoices. It was billable time I wasn’t billing. I built a small system of AI agents to take over the repetitive parts of my freelance business, and I now run client work through them before I ever open my code editor.

By “agent,” I mean a script that uses a language model to make decisions and call tools on its own, not just a chat window where I type prompts. My agents can read an inbox, query a database, write a file, and send a message without me clicking through every step.

## The stack I use

I keep the stack boring so it does not break while I am asleep. The pieces are:

- A local LLM API running on a small VPS, so client data does not leave my machine.
- A Python orchestrator that chains model calls together.
- A vector database that stores past project briefs, client style guides, and contract templates.
- Read/write access to my Gmail via IMAP/SMTP and my invoicing app via its API.
- A task queue so agents retry if an API call fails.

The total monthly cost is under twenty dollars, mostly for the VPS and API tokens.

## How a client project flows through the agents

### 1. Intake
When a new inquiry hits my inbox, an agent reads the thread, extracts the client’s budget, timeline, and technical requirements, and writes a summary into my CRM. It then drafts a reply asking for any missing details. I review the draft and hit send. This cut my intake time from about ninety minutes to under ten minutes per client.

### 2. Scoping and proposals
Once the client confirms, a second agent pulls relevant past proposals from the vector database, matches the tone of previous emails with that client, and generates a first draft of the scope of work. It includes line items, deliverables, and a payment schedule. I edit the numbers and send it. What used to take half a day now takes twenty minutes of my review time.

### 3. Delivery support
During the build phase, I use an agent to write boilerplate code, generate unit tests, and review pull requests for obvious security issues. It does not ship production code. It flags things like hardcoded API keys or missing error handling, and I fix or dismiss the findings. I estimate it catches about forty percent of the basic mistakes I would otherwise find in manual code review.

### 4. Invoicing and follow-up
When a project is marked complete, an agent drafts the invoice in my accounting app, attaches the final deliverables, and sends it. If payment is not received within seven days, the agent sends a polite reminder. It does not escalate beyond the second reminder; that is my job.

## The honest limitation

Agents are bad at nuance. They will use the wrong client name, misread a tone, or invent a deadline that was never discussed. I never let an agent send a final message without my review. The trade-off is that I spend as much time auditing agent output as I save in drafting it. The net gain is still positive, but it is not fully autonomous, and I do not expect it to be.

## Getting started

Pick one repetitive task that costs you more than an hour a week. Connect a language model to that one tool—email, calendar, or invoicing—and let it draft, not act. Add write access only after you have reviewed fifty outputs and trust the pattern. Freelancing with agents works best when they handle the structure and you handle the judgment.
