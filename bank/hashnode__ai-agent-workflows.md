# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I stopped building chatbots and started building agents when I realized a conversation is not a workflow. A workflow has inputs, defined steps, decision points, and outputs. An agent simply decides which step comes next. That distinction changed how I automate repetitive work.

Here is the system I use, the specific tools I rely on, and the one trade-off I accept every time.

## The core loop

Every agent workflow I build follows the same six-step skeleton:

1. **Trigger** – A webhook, cron job, or new row in a database starts the run.
2. **Parse** – An LLM extracts structured data from unstructured input using JSON mode. I set temperature to 0.2 here so the output is predictable.
3. **Retrieve** – The system queries a vector database for relevant context. I use pgvector when the data already lives in Postgres, and Pinecone when I need a standalone index.
4. **Decide** – A router agent reads the parsed input and retrieved context, then picks one of three paths: resolve automatically, draft for review, or escalate to a human.
5. **Act** – The chosen path executes. This might mean sending an email, updating a CRM record, or posting to Slack.
6. **Log** – Every input, decision, and output writes to a database table so I can audit failures later.

## A concrete example

I run a workflow that processes inbound support tickets. It handles about 400 tickets per week without human intervention.

- **Step 1:** A new ticket hits the helpdesk API.
- **Step 2:** The parser extracts the customer name, product tier, and issue category. It returns JSON like `{"tier": "enterprise", "category": "billing", "urgency": "high"}`.
- **Step 3:** It searches the knowledge base for past billing resolutions and pulls the top three matches.
- **Step 4:** The router checks urgency. If the tier is enterprise and urgency is high, it escalates immediately. Otherwise, it attempts a draft.
- **Step 5:** If drafting, it writes a reply using temperature 0.7 and saves it as a draft in the helpdesk, not a sent message.
- **Step 6:** A human reviews drafts during business hours. Anything untouched for four hours gets sent automatically.

## Tools I actually use

For orchestration, I write the control flow in Python with LangGraph. It gives me explicit nodes and edges, which makes debugging easier than a black-box agent framework. When I need to hand a workflow to someone who does not code, I prototype the same logic in n8n and export the webhook URLs.

For models, I use the Anthropic API for reasoning steps and OpenAI’s API for structured extraction. I do not tie myself to one provider because rate limits and outages happen, and switching the model endpoint is a one-line change when the prompts are stable.

For state and memory, I keep short-term context in Redis with a 24-hour TTL. Long-term knowledge goes into the vector database. I do not let the agent maintain a running conversation history across unrelated tickets; each run starts clean unless a ticket ID links it to a previous case.

## Error handling and guardrails

Agents fail in ways that scripts do not. A script crashes; an agent hallucinates a tool call or enters a loop. I use three guardrails:

- **Max retries:** Three attempts per tool call, then fail closed.
- **Confidence threshold:** If the router’s confidence score is below 0.85, the ticket goes to a human queue instead of executing automatically.
- **Timeout:** Each agent step has a 30-second hard stop. If the model does
