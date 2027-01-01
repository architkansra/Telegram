# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Replacing Myself

I was hired to fix a broken intake process for a design agency. The owner manually copied form submissions into a spreadsheet, drafted custom proposals in Notion, and followed up by email. It took her about ten hours a week. I delivered an AI agent that monitors the form, researches the lead’s website, writes a proposal draft, and logs everything back into her CRM. She now spends twenty minutes a week reviewing drafts instead of ten hours writing them.

That is the work. I do not sell “AI” to clients. I sell the removal of repetitive manual labor, and I use AI agents as the engine.

## What I mean by an AI agent

To me, an agent is not just a chatbot. It is a scripted workflow that uses a large language model to make decisions, call tools, and chain steps together without a human clicking “continue” between each one.

A typical agent I build follows this shape:

1. **Trigger**: A webhook, scheduled cron job, or new row in a database.
2. **Reasoning step**: The model reads input and decides what to do next.
3. **Tool use**: It calls an API, scrapes a page, queries a database, or sends a message.
4. **Memory**: It writes results back to storage so the next step has context.
5. **Human checkpoint**: A Slack message or email waits for approval before anything goes to the client.

I mostly build these with Python, CrewAI, and the OpenAI API. For clients who need no-code maintenance, I wire the same logic through n8n and Anthropic’s API. The stack matters less than the boundary: the agent handles execution, I handle architecture and quality control.

## A real client workflow

Here is how a recent project actually went, with numbers.

**Client**: A solo consultant who onboards new clients through Typeform.
**Problem**: Every new submission required manual research, a custom welcome packet, and calendar coordination. Roughly four hours per client.
**Goal**: Cut onboarding time to under thirty minutes.

### Step 1: Define the edges
Before writing code, I mapped the manual process on paper. I wrote down every decision point (“If budget is under $5k, send tier A packet”) and every system involved (Typeform, Google Calendar, Stripe, Gmail). If a step required subjective judgment—like deciding whether a client is a good cultural fit—I marked it as a human checkpoint and did not automate it.

### Step 2: Build the agent
I used CrewAI with three agents:
- **Researcher**: Takes the Typeform input, visits the lead’s website, and summarizes services, team size, and tech stack.
- **Writer**: Drafts the welcome packet and proposal based on the research summary and a template I provided.
- **Router**: Checks calendar availability, creates a Stripe payment link, and drafts the email.

The whole run costs about $0.12 in API tokens and takes ninety seconds.

### Step 3: Test edge cases
I ran the agent against twenty past submissions. It failed on three: one lead had no website, one used a generic email domain, and one submitted a budget range that broke the conditional logic. I added fallback rules and a “needs review” flag for those cases.

### Step 4: Hand off
I delivered a GitHub repository, a README with environment variables, and a Loom video showing how to restart the worker. The client pays a monthly retainer for monitoring and prompt tuning, not for the software itself.

## How I price this work

I do not charge by the hour for agent builds. If I did, faster delivery would mean less income. Instead, I use value-based pricing with three components:

- **Discovery and mapping**: Flat fee,
