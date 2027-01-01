# AI agent workflows

# How I Build AI Agent Workflows That Run Without Supervision

I spent three months debugging a workflow that summarized support tickets. It worked perfectly in the demo and failed in production because the agent kept asking for clarification instead of escalating to a human. That taught me the difference between an LLM chatbot and an agent workflow: a workflow is a directed graph where each node can call tools, read prior outputs, and decide the next step without waiting for a person to type a prompt.

Here is the stack I use and the exact pattern I follow.

## The stack

- **Orchestration:** LangGraph. It lets me define cycles, conditional edges, and state persistence so the agent can resume after a failure.
- **Reasoning model:** GPT-4o via the OpenAI API. I set temperature to 0.2 for deterministic routing decisions and 0.7 for generative steps like drafting copy.
- **Memory:** Supabase with pgvector. I store conversation summaries and entity extractions so later nodes can reference facts from earlier in the run.
- **Tools:** Slack API, Gmail API, and a lightweight Python scraper for public websites. Each tool is wrapped in a try/except block with a structured error schema.
- **Scheduling:** n8n triggers the graph via webhook when a record is created in my database.

## A concrete workflow: inbound lead qualification

I run this graph every time a new lead submits a form on my site. It has seven nodes.

1. **Receive webhook.** n8n captures the form payload and pushes it into the LangGraph state.
2. **Enrich.** A Python node hits a company-data API using the lead’s email domain and adds industry, employee count, and tech stack to the state.
3. **Score.** An LLM node reads the enriched record and returns a score from 1 to 100 plus a one-sentence rationale. I prompt it with hard rules: enterprise domains get +20, free email domains get -30, and missing company websites get an automatic fail.
4. **Branch.** If score is above 80, go to node 5. If below 40, go to node 6. Anything in between goes to node 7.
5. **High-priority route.** Draft a Slack message to the sales channel with the lead details and score. Post it immediately.
6. **Low-priority route.** Archive the record in Supabase and send no notification.
7. **Manual review route.** Draft an email to the account manager but do not send it. Write the draft to Supabase and flag it for human approval.

## Error handling and retries

API calls fail. I wrap every tool call in a retry loop with three attempts and exponential backoff starting at two seconds. If all three fail, the graph transitions to an `error_handler` node that logs the failure to Supabase and sends a Slack alert to me. I do not let the agent retry indefinitely because I once watched a loop burn through $14 in API credits in ten minutes trying to reach a down endpoint.

## Human-in-the-loop gates

I never let an agent send email or charge a credit card without a human approval step. The draft lives in the database. A person clicks approve, and only then does the wrapper call the Gmail API. This adds about ten minutes of latency for high-value leads, but it prevents the agent from hallucinating a price or promising a feature we do not have.

## Numbers I track

- Average graph execution time: 4.8 seconds per lead.
- Cost per run: roughly $0.09 in LLM and API tokens.
- Routing accuracy: about 90% of leads land in the correct branch on the first pass.
- Manual overrides: roughly 10% of scores are
