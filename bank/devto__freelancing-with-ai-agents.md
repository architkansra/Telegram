# Freelancing with AI agents

# How I Freelance Using AI Agents

I run a freelance business building landing pages and email automation for SaaS clients. For a long time, I wrote every draft and wired every integration myself. Then I started handing off the repetitive pieces to AI agents. Now I run a small crew of agents that draft copy, summarize client briefs, and generate starter code before I ever open a text editor.

Here is how the system works, what I charge, and where it breaks down.

## The Setup

I use four main pieces:

- **CrewAI** to orchestrate the agents
- **Make.com** to move data between my inbox, Notion, and the agents
- **Slack** as the control panel where I approve or reject outputs
- **Stripe** for invoicing once a project is marked complete

I do not let agents talk directly to clients. They talk to me, and I talk to clients.

## My Agent Crew

I run four agents on repeat:

1. **Brief Reader** – Reads a new client intake form in Notion and writes a one-page project summary with scope, deadlines, and red flags.
2. **Copy Drafting** – Takes the project summary and writes three variations of hero copy and a five-email nurture sequence.
3. **Starter Code** – Writes a basic Next.js page structure and connects placeholder form endpoints so I am not starting from a blank file.
4. **QA Review** – Reads my final draft and flags broken links, missing alt text, or inconsistent tone.

When a new client submits a brief, Make.com triggers the crew. Within about twenty minutes, I have a Slack message with the project summary, draft copy, and code scaffold. I spend thirty minutes editing, send it to the client, and mark the job complete in Notion, which triggers the Stripe invoice.

## Pricing and Numbers

I charge $900 for a landing page with email sequence. Before using agents, that same project took me roughly sixteen hours and I charged $1,400. With agents handling the first draft, I spend about four hours per project and keep the same effective hourly rate while delivering faster. The client pays less, I finish sooner, and I can take on more projects without burning out.

I currently run three to four of these projects per month. The agent subscription and API costs run about $60 per month, which is less than one hour of my billed time.

## One Honest Limitation

Agents are bad at nuance. A client might say they want something "premium but not corporate," and the agent will produce generic luxury clichés because it does not know the client's brand voice. I have to rewrite the tone almost every time. If I skip my review pass and send agent output straight to a client, the project usually comes back with edits. The agents handle structure and volume; I handle judgment and taste.

## What I Would Do Differently

If I were starting over, I would build the Brief Reader agent first. Everything else flows from understanding the client's actual request. I spent too much time automating code generation before I had a reliable way to capture project requirements, which meant my agents were solving the wrong problems.

If you freelance in any service with repeatable deliverables, start with one agent that summarizes the brief. Everything else is optional.
