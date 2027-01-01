# AI agent workflows

# Building AI Agent Workflows That Run Without Supervision

The first agent I built sent the same email to a customer three times because it could not tell when a task was finished. It had access to a Gmail API tool, a web search tool, and a language model, but no clear stopping condition. I learned that an agent is not just a model with tools; it is a state machine that decides which tool to call, when to call it, and when to stop.

Here is how I build agent workflows now, the stack I use, and the one trade-off I accept every time.

## What I mean by an agent workflow

An agent workflow is a directed graph where nodes are agents or tools, and edges are routing decisions. Instead of prompting a model once and reading the output, I define roles, give each role a narrow set of tools, and let them pass work to each other until a completion condition is met.

A typical workflow I run looks like this:

1. **Ingestor** watches an inbox or form submission and extracts structured data.
2. **Researcher** queries a vector database and the web to find context.
3. **Writer** drafts a response using that context.
4. **Reviewer** checks the draft against a rubric and either approves it or sends it back with notes.
5. **Publisher** sends the approved draft through an API and logs the result.

If the Reviewer rejects the draft, the graph loops back to the Writer. I cap that loop at three attempts. If it still fails, the item goes to a human queue.

## The stack I actually use

I do not chase new frameworks. I use tools that let me inspect state and retry failed steps.

- **Language models:** OpenAI GPT-4 and Anthropic Claude, accessed through their APIs. I route simple classification to the cheaper model and complex reasoning to the more expensive one.
- **Orchestration:** LangGraph for the graph logic, because it exposes state checkpoints and lets me resume a run after a failure.
- **Memory:** PostgreSQL with pgvector for conversation history and document embeddings. Redis for short-lived locks that prevent duplicate runs.
- **Tools:** Gmail API, Slack webhook, Serper for search, and a custom Python tool for database reads.
- **Deployment:** n8n as the entry point that receives webhooks and triggers the Python agent process.

## A concrete example: customer support triage

I built a workflow that handles incoming support emails. Here is the exact sequence:

1. A webhook receives the email and writes a record to PostgreSQL with status `pending`.
2. The **Classifier** agent reads the subject and body, then assigns one of five categories: billing, technical, feature request, spam, or other. It outputs a JSON object with `category` and `confidence`.
3. If confidence is below 0.8, the email is routed to a human agent and the workflow ends.
4. If the category is `billing`, the **Billing Agent** queries the payments table using the customer email, pulls the last three invoices, and drafts a reply.
5. If the category is `technical`, the **Technical Agent** searches the internal knowledge base stored in pgvector, retrieves the top three chunks, and drafts a reply with citations.
6. The **Reviewer** agent compares the draft to a style guide: no more than two paragraphs, no promises of refunds, all links must start with `https://`.
7. If the Reviewer approves, the **Publisher** sends the email via Gmail API and updates the PostgreSQL record to `sent`.
8. If the Reviewer rejects, it returns specific feedback. The Writer revises. After three failed revisions, the record moves to `needs_human_review`.

I run about 400 of
