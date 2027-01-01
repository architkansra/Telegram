# Agent pipelines

# Building Agent Pipelines That Run Without Supervision

I started building agent pipelines after a manual data entry task ate six hours of my week. I needed a system that could take raw input, pass it through specialized agents, and spit out a finished result without me checking every step. What follows is the exact architecture I use, the tools I rely on, and the one trade-off I still live with.

## What an agent pipeline actually is

An agent pipeline is a sequence of LLM-powered agents where the output of one agent becomes the input of the next, with state carried between steps. Unlike a single chatbot that tries to answer everything, each agent in the pipeline has one narrow job: validate, research, score, draft, or route. I treat them like stations on an assembly line.

## My stack

I run these pipelines on a stack I have used for over a year:

- **Orchestration:** LangChain and CrewAI for agent definition
- **State and caching:** Redis
- **API layer:** FastAPI
- **Scheduling and triggers:** n8n
- **LLM providers:** OpenAI and Anthropic, switched per agent based on cost and speed

A full pipeline run costs me between $0.03 and $0.08 in API tokens, depending on how much research each agent performs.

## The pipeline I run weekly

Here is the concrete flow I use for processing inbound leads. It has five stages.

**Stage 1: Intake agent**  
Receives a JSON webhook payload. Validates that name, email, and company are present. Rejects about 12 percent of submissions immediately for missing fields. Returns a normalized object or an error code.

**Stage 2: Research agent**  
Queries three public data sources using the company domain. Caches results in Redis so repeated lookups for the same domain do not cost extra tokens. Outputs a structured summary with industry, size, and tech stack signals.

**Stage 3: Scoring agent**  
Assigns a score from 0 to 100 based on five hardcoded rules. Leads below 70 are archived. Leads above 70 move forward. I tuned these weights manually over two months of trial and error.

**Stage 4: Draft agent**  
Writes three email variants using a 400-word prompt template that includes the research summary and score. Each variant targets a different pain point. Output is plain text, not HTML.

**Stage 5: Router**  
Sends high-scoring leads to a Slack channel and medium-scoring leads to an email queue. Low-scoring leads go to a spreadsheet for later review.

## Error handling and retries

Every agent wraps its call in a retry block. If an LLM call times out or returns malformed JSON, the system retries twice with exponential backoff. After three failures, the item drops into a dead-letter queue that I review once a week. Without this, one bad API response would stall the entire pipeline.

## The honest limitation

The biggest trade-off is observability. When a chain of four agents produces a weird output, tracing exactly which agent introduced the error takes time. I once spent an afternoon debugging a scoring agent that was penalizing valid leads because a research agent returned empty JSON, and the pipeline treated null as zero instead of halting. Debugging distributed agent logic is harder than debugging a single script.

## How to start

Pick one repetitive task with clear inputs and outputs. Build a pipeline with two agents first: one to validate the input, and one to transform it. Add a third agent only after the first two run cleanly for a week. Give each agent a strict schema for what it accepts and what it returns. Do not try to make one agent do everything. That is how pipelines
