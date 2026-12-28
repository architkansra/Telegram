# Agent pipelines

# Building Agent Pipelines That Run Without Babysitting

I stopped trusting single AI agents to handle multi-step work after one looped for four hours and burned through fourteen dollars in tokens before I killed the process. That was when I switched to pipelines. An agent pipeline chains multiple specialized agents together so each one does one job, passes structured output to the next, and stops when the work is done. I have been running them in production for months, and they have replaced fragile scripts and manual copy-paste workflows across my projects.

Here is how I build them, what tools I use, and where they still break.

## The architecture I actually use

I treat a pipeline like an assembly line. Each station is an agent with a narrow responsibility, a strict input schema, and a defined output contract. I do not let one agent "figure it out." I force it to choose from a small set of actions.

My standard stack looks like this:

- **Orchestration:** LangGraph or CrewAI, depending on whether I need conditional branching (LangGraph) or sequential role-play (CrewAI).
- **Language model:** A mid-sized model for planning and verification, a smaller model for classification, and a larger model only for synthesis.
- **State store:** Redis for short-term pipeline state, PostgreSQL for final records.
- **Tool sandbox:** A Docker container with a 30-second execution timeout per tool call.
- **Observability:** LangSmith or Arize Phoenix for tracing every hop in the chain.

I keep the total pipeline budget under two dollars per run by routing simple classification tasks to cheaper models and reserving the expensive model for the final answer.

## A concrete pipeline: research-to-brief

This is the exact flow I use to turn a raw topic into a published-ready brief.

### Stage 1: Intake and validation
Input: a topic string and a word-count target.
The intake agent checks that the topic is under five hundred characters and rejects anything that looks like a request for disallowed content. If it passes, it assigns a run ID and writes the initial state to Redis.

### Stage 2: Planner
Input: the validated topic.
Output: a JSON plan with no more than eight steps. Each step names a tool (web search, document load, calculator) and the expected output type. If the planner returns invalid JSON, the pipeline retries up to three times with a stricter system prompt before failing.

### Stage 3: Executor
The executor runs the plan step by step. For every tool call, I enforce a thirty-second hard timeout. If a web search hangs, the step fails and the pipeline moves to a fallback step rather than waiting indefinitely. I log every tool call and its latency to PostgreSQL.

Typical numbers for a four-step research run:
- Total wall-clock time: 60 to 110 seconds.
- Token usage: 8,000 to 22,000 tokens.
- Tool calls: 3 to 6.
- Failure rate on clean inputs: under five percent.

### Stage 4: Verifier
A separate agent checks the executor's output against a rubric: citations present, no hallucinated URLs, word count within ten percent of target. If it fails, the pipeline sends the draft back to the executor once with the verifier's notes. If it fails a second time, the pipeline marks the run as needs-review and queues it for a human.

### Stage 5: Sink
The final agent formats the brief into Markdown, writes it to PostgreSQL, and pushes a notification to a Slack channel. The run ID is tagged so I can trace any output back to the exact model versions and prompts used.

## Why pipelines beat single agents

A single agent trying to research, write, and fact-check in one pass tends to drift. It forget
