# Freelancing with AI agents

# How I Freelance With AI Agents

The first client project I handed off to an agent was a lead list for a SaaS founder. I used to do it manually: search, copy, paste, verify. Six hours of clicking. The agent did it in eighteen minutes and returned a spreadsheet with five hundred rows.

I do not call this "prompt engineering." An agent is a system that plans a task, calls tools, checks its own output, and only hands me the result when it meets a threshold I set. My job is to build the system, monitor the edge cases, and bill for the outcome.

## My stack

I keep the stack boring so I spend time on client work, not infrastructure.

- **Orchestration:** CrewAI. I define agents with roles—researcher, validator, writer—and let them hand tasks to each other.
- **Browser automation:** Browserbase. It runs headless browsers with proxy rotation so agents can scrape public company pages without getting blocked.
- **LLM:** Anthropic Claude via API. I use it for extraction and drafting because it follows long instructions better than the alternatives I tested.
- **Workflow glue:** n8n. It receives webhooks from clients, triggers the CrewAI flow, and pushes results to a Google Sheet.
- **Validation:** NeverBounce. Every email the agent finds gets checked before it reaches the client.
- **Payments:** Stripe. I send a payment link after the client approves the sample.

Monthly tool cost runs between $80 and $160 depending on volume. I bill clients per project, not per hour.

## A repeatable workflow: prospect research

Here is the exact flow I run for outbound lead generation.

**Step 1: Intake.** The client fills out a Typeform with their ideal customer profile: industry, employee count, location, and the technologies their prospects use. Typeform sends the data to n8n via webhook.

**Step 2: Discovery.** The researcher agent searches for companies matching the profile. It opens company websites and LinkedIn pages through Browserbase, looking for contact pages and team listings.

**Step 3: Extraction.** A second agent pulls names, job titles, and email patterns from the pages it finds. It outputs raw rows to a temporary sheet.

**Step 4: Validation.** n8n sends the email list to NeverBounce. Anything marked invalid or risky gets deleted.

**Step 5: Personalization.** A writer agent reads the company’s blog or recent press release and drafts a one-sentence opener for each lead. It attaches that opener to the row.

**Step 6: Delivery.** The final sheet lands in a Google Sheet shared with the client. n8n pings me on Slack when the job is done.

I typically deliver five hundred verified leads with openers in under four hours of agent runtime. My active involvement is about forty-five minutes: reviewing the intake, checking a sample of ten rows, and sending the link.

## Pricing and positioning

I stopped charging hourly the moment I started using agents. If I bill by the hour, I get paid less as the system gets faster. That is a bad trade.

I price per outcome. A batch of five hundred validated, enriched leads with custom first lines is a fixed package. I quote $1,200. The client pays for the list, not for my clicks. If the agent finishes in twenty minutes or four hours, the price is the same.

I only take on tasks that are:
- Rules-based enough to describe in a prompt
- Repetitive enough that a human would burn out
- Verifiable enough that I can check a sample quickly

I do not use agents for strategy, high-stakes negotiation, or anything that requires a legal signature.

## The honest limitation

Agents break when websites change their layout
