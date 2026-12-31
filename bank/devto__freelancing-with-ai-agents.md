# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Setup

I use AI agents to handle the repetitive parts of my freelance work. Not to replace me, but to handle the parts that used to eat my evenings.

Here is how I have it set up, what I charge, and where the system breaks down.

## The stack I actually run

I work as a freelance developer and technical writer. My agent setup is built around three layers:

- **Orchestration:** Python with LangChain for chaining prompts and managing tool use.
- **Memory:** A vector database so the agent remembers client preferences and past project specs across conversations.
- **Execution:** An LLM accessed via API for reasoning, plus Make.com for moving data between my inbox, calendar, and invoicing software.

I do not use a single "autopilot" button. Instead, I run small, single-purpose agents for specific tasks.

## How a client project flows through the agents

### 1. Intake and qualification

When a new inquiry hits my contact form, an agent reads the message, extracts the budget, timeline, and technical requirements, and scores the lead from 1 to 10. If the score is above 7, it drafts a reply asking three clarifying questions. If it is below 4, it sends a polite decline.

I used to spend about 45 minutes on every inquiry. Now I spend about five minutes reviewing the agent’s draft and hitting send.

### 2. Scoping and proposals

Once a client is interested, I paste their brief into a scoping agent. It reads the requirements and outputs:

- A list of deliverables
- An estimated hour range
- A line-item price
- Risks it spots in the brief

I review that output, adjust the numbers, and turn it into a proposal. A proposal that used to take me two hours now takes me twenty minutes.

### 3. Execution

For development work, I use a coding agent to generate boilerplate and write unit tests. For writing work, I use a research agent to pull source material and structure a first draft.

On a typical $1,000 project, the agent produces roughly 60 percent of the first draft. I spend the rest of the project editing, refactoring, and integrating.

### 4. Delivery

Before anything reaches a client, I run it through a final QA agent that checks for broken links, placeholder text, and inconsistent terminology. Then I do a manual pass myself.

## The numbers

- I usually juggle three to four active clients at a time.
- My projects typically bill between $800 and $1,500.
- Without agents, I could comfortably handle two clients. With them, I handle four without working weekends.
- My administrative time per project dropped from about six hours to roughly ninety minutes.

## The honest limitation

The biggest trade-off is trust. I cannot send agent output straight to a client. Agents confidently invent facts, misread requirements, and write code that runs on my machine but fails in the client’s environment. Every deliverable needs a full human review before it leaves my inbox. The agents save me time on drafting, but they do not save me from accountability.

## What I would tell someone starting

Pick one repetitive task in your freelance workflow—proposal writing, lead qualification, or first-draft generation—and build an agent for that one thing. Do not try to automate your entire business at once. Start small, keep a human in the loop, and treat the agent as a junior subcontractor who works fast but needs constant supervision.
