# AI agent workflows

# Building AI Agent Workflows: A Practitioner’s Setup

The first time I turned an AI agent loose on a research task, it searched the same URL four times, cited a page that returned a 404, and still marked the job complete. I learned quickly that an agent is not a magic button. It is a loop: the model picks a tool, runs it, reads the output, and decides what to do next. My job is to build guardrails around that loop so it produces useful work instead of spinning in circles.

Here is the workflow I run, the tools I use, the numbers I track, and the one trade-off I accept.

## The core loop I use

I treat every agent workflow as a state machine with four repeating stages:

1. **Plan** – The agent breaks a goal into ordered subtasks.
2. **Act** – It calls a tool: search, database query, API request, or code execution.
3. **Observe** – It reads the tool output and updates its internal state.
4. **Decide** – It either acts again, hands off to another agent, or stops.

I run this in Python using LangGraph for state management and the OpenAI API for the model layer. For search I use Tavily. For long-term memory I use PostgreSQL with the pgvector extension. Notifications go through a Slack webhook.

## A concrete workflow: research-to-draft pipeline

I built one pipeline that takes a topic string and returns a fact-checked draft. Here is how it executes:

**Step 1: Input and planning**  
I pass a topic to a planner agent. It outputs three to five sub-queries in JSON. Example input: `"explain how vector databases store embeddings"`. Example output: `["what is an embedding", "how does HNSW indexing work", "cosine similarity vs dot product", "pgvector implementation limits"]`.

**Step 2: Parallel research**  
A researcher agent runs the sub-queries through Tavily search. It saves each result’s title, URL, and snippet into PostgreSQL. I cap this at eight total search calls per run to control cost.

**Step 3: Drafting**  
A writer agent pulls the saved snippets from the database and writes a draft. It must include inline citations pointing to the stored URLs. I give it a strict word ceiling—usually 800 words—so it does not ramble.

**Step 4: Review**  
A review agent reads the draft and checks every claim against the saved snippets. If it finds a claim with no source, it flags the sentence and asks for a rewrite. It can request up to two revision loops.

**Step 5: Human gate**  
Before anything publishes, the draft lands in a Slack channel with Approve and Reject buttons. I click one. If I reject, the workflow ends and I edit manually. If I approve, a publisher agent pushes the draft to my CMS through its REST API.

## Numbers I track

I log every run in a simple spreadsheet. Across roughly fifty runs, here is what I see:

- **Tool calls per run:** 8 to 12
- **API cost per run:** $0.45 to $0.90, mostly from the model and search calls
- **End-to-end time:** 3 to 6 minutes
- **First-pass approval rate:** about 70 percent
- **Common failure:** the researcher agent returns irrelevant results because the sub-queries were too broad

I set two hard limits in code: a maximum of five agent iterations per subtask, and a maximum spend of $2.00 per workflow run. If either limit is hit, the agent stops and sends me an alert.

## The honest limitation

The biggest trade-off is debug
