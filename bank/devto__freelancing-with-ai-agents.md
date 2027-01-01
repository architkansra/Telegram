# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What Actually Bills

I sold my first AI agent project as a "lead-qualification assistant" for a boutique marketing agency. The client did not want to hear about large language models. They wanted fewer unqualified calls and a faster way to route interested prospects. I delivered a system that ingested intake form submissions, asked follow-up questions over email, and tagged responses in their CRM. I billed a flat build fee plus a monthly retainer. That project changed how I price freelance work.

Here is how I approach freelancing with AI agents, the tools I use, and where the work actually breaks down.

## What I sell

I do not sell "AI." I sell outcomes that happen to be handled by agents. An agent, in my practice, is a program that receives a goal, selects tools, executes steps, and checks its own output before reporting back. The client pays for the result—cleaner data, faster responses, fewer manual handoffs—not for the model underneath.

My typical engagements fall into three patterns:

- **Intake and qualification:** Web form leads get routed through an agent that asks clarifying questions and updates a spreadsheet or CRM.
- **Report assembly:** An agent pulls data from two or three APIs, summarizes anomalies, and drafts a weekly brief for a client's team.
- **Support triage:** Incoming messages are categorized, answered when confidence is high, and escalated to a human when they are not.

## My stack

I keep the stack boring so I can support it without rewriting everything every quarter.

- **Language:** Python
- **Agent frameworks:** LangChain or CrewAI, depending on whether I need linear task chains or role-based collaboration
- **Models:** API access to one large generalist model and one smaller, cheaper model for classification tasks
- **Memory and retrieval:** PostgreSQL with pgvector for document lookup
- **Deployment:** A small Linux VPS running Docker containers
- **Payments:** Stripe invoices for the build fee and recurring retainer
- **Client updates:** A private GitHub repository with a README that explains how to restart the agent and where to find logs

I avoid no-code agent builders for client work. They are fine for prototypes, but I need version control, private API keys, and the ability to move the code to the client's own server if the contract ends.

## A typical project, step by step

1. **Discovery call.** I ask what the manual process looks like now, who does it, and how many hours it costs per week. I also ask what "done" looks like in numbers—fewer unqualified leads, faster response time, or fewer hours spent copying data.
2. **Specification.** I write a one-page document listing inputs, tools the agent may call (email, CRM API, web search, database), success criteria, and what happens when the agent is unsure.
3. **Build.** I write the agent in Python, usually starting with a single task chain. I hard-code a few test inputs and run them manually before connecting any live client data.
4. **Edge-case testing.** I feed the agent 10 to 20 real-ish examples, including messy ones: missing fields, typos, contradictory answers, and requests outside its scope. I log every failure.
5. **Client review.** I show the client the logs, not a polished demo. They need to see where the agent hesitates so they understand it is not magic.
6. **Deployment.** I deploy to the VPS, set up API key rotation, and connect monitoring so I get alerted if error rates spike.
7. **Handoff and retainer.** I train the client's team on how to pause the agent, where to find transcripts, and how to request changes. The monthly retainer covers monitoring
