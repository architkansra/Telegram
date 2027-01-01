# AI agent workflows

# Building Deterministic AI Agent Workflows That Actually Run Unattended

I spent three hours watching an agent loop itself into a fourteen-dollar API bill because it could not decide which tool to call next. It kept searching the same database, rewriting the same summary, and asking me to clarify a question it had already answered. That was the moment I stopped treating AI agents like smarter chatbots and started building them like scheduled jobs with hard guardrails.

An AI agent workflow is a loop where a large language model decides which tool to use, executes that tool, reads the result, and decides what to do next—repeating until a condition is met. Without strict boundaries, that loop becomes expensive and unpredictable. The workflows I run in production treat the model as a controller, not an autonomous employee.

## The stack I use

I orchestrate everything through n8n, with LangChain handling the agent logic and Pinecone storing vectorized context. The model is accessed via API with a hard monthly budget alert. For state between steps, I write to SQLite so a workflow can pause, wait for a human, and resume without losing its place.

Key settings I never leave to default:

- **Temperature:** 0.1 for classification and extraction steps, 0.6 for drafting or summarization
- **Max tool calls per run:** 5
- **Timeout per tool step:** 30 seconds
- **Retry policy:** 3 attempts with exponential backoff, then fail to a human queue
- **Daily cost cap per workflow:** $2.00

## A concrete workflow: support ticket triage

Here is the exact sequence I use for incoming support tickets:

1. **Ingest.** A ticket arrives via webhook. The workflow extracts the subject, body, and customer tier.
2. **Classify.** The model reads the ticket and assigns one of five categories: billing, technical, feature request, spam, or other. If confidence is below 0.85, it flags for manual review.
3. **Retrieve context.** The agent queries Pinecone for the three most relevant help-center articles based on the ticket text.
4. **Draft response.** Using the retrieved articles and the customer’s tier, the model drafts a reply. It must cite at least one article by ID.
5. **Validate.** A deterministic script checks that the draft contains no refund promises, no PII, and no external links outside the knowledge base.
6. **Approve.** The draft lands in a Slack channel. A human clicks approve or reject. The workflow pauses here.
7. **Send.** On approval, the response is sent through the help-desk API and the ticket is marked resolved.

If any step fails validation or the human does not respond within four hours, the ticket escalates to a human agent queue and the AI workflow stops.

## State and memory

I do not rely on the model’s context window to remember what happened two steps ago. After each tool call, I write the result to a SQLite row keyed by the workflow execution ID. Before the next step, I load only the fields the model needs. This keeps prompts short, reduces token cost, and makes it possible to replay a failed run from any step.

## The honest limitation

Non-determinism is the trade-off I accept. Given the same ticket, the model might choose a different retrieval query or draft a slightly different tone on another run. That flexibility is why I use agents instead of rigid scripts, but it means I cannot fully automate audit trails or guarantee identical output for identical input. I mitigate this with the validation script and human approval gate, but I never let an agent send unreviewed messages to paying customers.

If you are building your first workflow, start with one tool and one approval gate. Add autonomy only after the deterministic parts are boringly reliable.
