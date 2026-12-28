# AI agent workflows

# How I Build AI Agent Workflows That Don't Break

The first agent I put into production cost me $47 in API calls before it completed a single task. It kept calling the same search tool, getting the same result, and deciding it needed more information. I had forgotten to set a recursion limit. That mistake taught me that an AI agent is not a chatbot with extra steps. It is a state machine with a language model at the center, and if you do not design the transitions carefully, it will run in circles until your budget runs out.

I define an agent workflow as three layers: an orchestrator that decides what happens next, a set of tools the agent can call, and a state store that remembers what already happened. Without all three, you do not have a workflow. You have a script that occasionally hallucinates.

Here is the pattern I use, the stack I rely on, and the one trade-off I accept every time.

## The stack I actually use

For orchestration, I use LangGraph. It lets me model the workflow as a graph with nodes and edges, and it persists state between steps so a crash does not wipe progress. For language models, I switch between OpenAI and Anthropic depending on whether I need stronger reasoning or tighter instruction following. For long-term memory, I use Pinecone, though Weaviate works just as well. For triggering the workflow from external events, I use n8n. All the custom logic lives in Python.

I do not chase the newest framework. I pick tools that expose explicit state and let me set hard limits on tool calls, token usage, and execution time.

## A concrete workflow: support ticket triage

I built this workflow to handle incoming support tickets. It runs entirely without human intervention until the final send step.

**Step 1: Ingest.** A ticket arrives through a webhook in n8n. The payload includes the subject, body, customer tier, and timestamp. I push this into the graph state as the initial message.

**Step 2: Classify.** A classifier LLM reads the ticket and returns one of four labels: billing, technical, feature-request, or spam. I constrain the output to a JSON schema so the next node can parse it without guessing. If the classifier returns anything outside the schema, the workflow retries up to three times before routing to a human queue.

**Step 3: Retrieve.** If the ticket is technical or billing-related, the agent queries Pinecone for the five most similar resolved tickets from the past. I use a cosine similarity threshold of 0.75. This gives the drafting model real examples instead of generic advice.

**Step 4: Draft.** A drafting LLM writes a response. It is instructed to cite the retrieved ticket IDs and never invent policy details. I cap this step at 1,000 output tokens to prevent runaway costs.

**Step 5: Review gate.** For enterprise customers, the draft pauses for human approval. For standard customers, it sends automatically if a confidence score from the classifier is above 0.9.

**Step 6: Send or log.** The approved draft goes back through n8n to the help desk platform. If rejected, the workflow loops back to Step 4 with the reviewer's notes appended to the state.

## Hard limits I set

Every agent workflow I build gets these constraints:

- Maximum five tool calls per execution. If the agent needs more, it stops and asks for help.
- Ten-second timeout per LLM call. Slow models block the whole graph.
- Three retries on tool failure, then escalate.
- State checkpointing after every node. If the process dies at Step 4, it resumes at Step 4, not Step 1.
- Cost ceiling per run. I calculate the expected token cost before deployment and kill the workflow if it approaches twice that amount.
