# AI agent workflows

# How I Build AI Agent Workflows That Actually Finish

I stopped treating LLMs as oracles and started treating them as interns. That single shift changed how I automate work. An agent workflow is not a long prompt. It is a loop where a model calls tools, inspects the result, and tries again until a specific condition is met. Without that loop, you just have a chatbot that guesses.

Here is the pattern I use, the tools I actually reach for, and where it breaks down.

## The four-node loop

Every agent workflow I ship follows the same skeleton. I name the nodes by what they do, not by the technology behind them.

**1. Planner**
Receives the goal and writes a numbered task list. I keep the temperature low, around 0.2, so it does not get creative with the order. Output example:
1. Fetch support tickets from March.
2. Categorize each ticket by issue type.
3. Calculate the percentage of billing-related tickets.
4. Draft a 200-word summary for the product team.

**2. Executor**
Picks one open task, selects a tool, and runs it. Tools I use include a SQL query runner, a web search function, and a PDF text extractor. The executor returns raw data only. It does not write prose.

**3. Critic**
Reviews the executor's output against the original task. If the SQL query returned zero rows because of a bad date filter, the critic flags it and sends the task back with a correction note. If the output is sufficient, it marks the task complete.

**4. Aggregator**
Collects all completed task results and assembles the final deliverable. This is usually a separate LLM call with a strict formatting instruction, such as "Return valid JSON only" or "Use Markdown headers, no introductory paragraph."

## Hard limits I set before deployment

Agents can run forever if you let them. I enforce three limits on every workflow:

- **Maximum iterations:** 6 loops total. If the goal is not met by then, the workflow halts and returns the best partial result.
- **Cost cap:** $0.50 per run. I track token usage in a simple table and kill the process if it approaches the threshold.
- **Tool timeout:** 30 seconds per external call. A hung API should not block the entire workflow.

## Tools in my stack

I do not chase new frameworks. I use tools that let me inspect every step and retry failed calls.

- **Orchestration:** LangChain when I need fine-grained control over prompts and state; CrewAI when I want to spin up a multi-agent setup quickly with less boilerplate.
- **Memory/state:** pgvector, because I already run Postgres and do not want to manage a separate vector database just to store conversation history.
- **LLM providers:** OpenAI API and Anthropic API. I keep both configured so a single-vendor outage does not stop critical workflows.
- **Triggers and scheduling:** n8n, self-hosted. It handles the cron job, webhook intake, and error alerts without me writing glue code.

## A concrete example: support ticket triage

I built a workflow that processes incoming support tickets and drafts responses for the team to review.

1. A new ticket arrives via webhook in n8n.
2. The planner agent breaks it into tasks: identify customer tier, check for duplicate tickets, search the knowledge base, draft response.
3. The executor queries the customer database, runs a similarity search against the knowledge base, and checks the ticket log for repeats.
4. The critic verifies that the knowledge base article actually addresses the customer's specific error message, not just a related topic.
5. The aggregator writes the draft response and attaches the relevant article links.

Cost per run
