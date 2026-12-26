# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client I billed for agent work was a logistics company that needed invoice data pulled from PDFs and matched against purchase orders. I quoted $1,200 for the project. It took me four hours to build the system, and another forty-five minutes to review the output. I still charged the full amount because I was selling the result, not my time.

That is the core shift. When you freelance with AI agents, you stop selling hours and start selling outcomes. An agent is just a loop: it takes a goal, selects a tool, checks the result, and repeats until the goal is met or it hits a preset limit.

## My stack

I keep the toolbox small so I do not spend my billable time maintaining infrastructure.

- **CrewAI** for orchestrating multiple agents with different roles.
- **LangChain** for chaining calls to language models and external APIs.
- **Supabase** for storing job state and client files.
- **n8n** for triggering agents when a client uploads a file to a shared folder.
- **Postman** for testing API connections before I wire them into an agent.

My LLM API budget is usually $20 to $40 per client project. I bill the client a flat project fee and treat the API cost as my overhead.

## A typical engagement

Step 1: Discovery call. I ask for the exact input and the exact output. Example: “Turn 500 supplier invoices into a reconciliation spreadsheet that flags any line item missing a purchase-order number.”

Step 2: I map the steps on paper before writing code.
- Agent A reads the PDF and extracts vendor name, date, total, and line items.
- Agent B cross-references each invoice against the client’s purchase-order database.
- Agent C writes mismatches to a review queue and logs clean records to a spreadsheet.

Step 3: I build a prototype with five to ten sample invoices. I run it myself and check every output. If the error rate is above 5 percent, I tighten the prompts or add a validation step before showing anything to the client.

Step 4: I hand off a private dashboard where the client can upload new files and download results. I include a “human review” button so a person can override the agent before data is finalized.

Step 5: I invoice a flat fee. For the invoice-matching project, that was $1,200. For a content-research agent that scraped competitor pages and summarized pricing, I charged $900. The client does not see my hourly rate because there is no hourly rate.

## What I tell clients

I am transparent that agents do the first pass and I do the final review. I phrase it like this: “I use automated agents to handle the repetitive extraction and matching. I review every output before it reaches you, and you can flag anything that looks wrong.”

This manages expectations. Clients understand they are paying for accuracy and speed, not for me to type every line item by hand.

## The honest limitation

Agents are bad at edge cases they have never seen. If a client sends an invoice in a format the parser has never encountered, the agent may hallucinate a total or skip a line item entirely. I have to build a manual review queue and spend time fixing exceptions, which means the system is never fully hands-off. I bill for that review time as part of the project fee, not as an open-ended support contract.

## Getting started

If you want to try this, pick one repetitive task you already do for clients. It should have clear inputs and clear outputs. Build a single agent that handles that task, run it on ten samples, and check the results yourself. Charge a flat fee for the outcome. Once that works, add a second agent for the next
