# Freelancing with AI agents

# Freelancing With AI Agents: A Workflow I Actually Use to Ship Client Work

I bill for outcomes, not keystrokes. The biggest change in my freelance practice came from treating AI agents as junior contractors with very specific job descriptions, not as a magic autocomplete box. When I scope work correctly, I can deliver a $900 automation project in roughly four focused hours instead of twelve. The difference is not the model. The difference is the workflow around it.

## What I mean by an AI agent

A chatbot answers questions. An agent has tools and can act in a loop. In my setup, the agent can read files, write files, run tests, call HTTP endpoints, and return a diff. I wrap model calls in a small Python service and expose a fixed tool list: `read_file`, `write_file`, `run_pytest`, `run_ruff`, `http_request`, and `git_diff`. The model I use depends on the task, but the contract stays the same: every action is logged, every file change is reviewable, and nothing is deployed automatically.

I do not let the agent invent its own tools. Tool sprawl is where reliability falls apart.

## The five-stage pipeline

### 1. Turn a messy brief into a spec

Clients send screenshots, half-formed ideas, and Slack messages. Before any code exists, I feed the brief into the agent with a strict output schema:

```json
{
  "goal": "string",
  "inputs": ["string"],
  "outputs": ["string"],
  "acceptance_criteria": ["string"],
  "risks": ["string"],
  "out_of_scope": ["string"]
}
```

The agent is allowed to ask clarifying questions, but only from a predefined list: data source, authentication method, update frequency, error handling, and delivery format. I review the JSON before it becomes a contract. This single step prevents most scope creep.

### 2. Scaffold from a template, not from scratch

I keep a repository template with the boring parts already done: project layout, linting config, test harness, CI file, and a README skeleton. The agent receives the approved spec
