# Agent pipelines

# Agent Pipelines: The Five-Stage Blueprint I Trust in Production

I built my first agent pipeline by wiring a planner directly to a browser tool and letting it run. It worked on the demo, failed on the third real request, and then spent eleven minutes trying to buy the same item twice. That was the day I stopped treating “agent” as a single model call and started treating it as a pipeline with checkpoints.

This is the shape I use now for production agent work: intake, plan, execute, review, finalize. It is not clever, and that is the point. Most of the failures I see in agent systems come from cleverness that has no rollback path.

## What an agent pipeline actually is

An agent pipeline is a state machine where each stage has a narrow job, a typed output, and a place to stop. The model is one worker inside the system, not the system itself. I use LangGraph for the state machine, Pydantic for every boundary, Redis for short-lived memory, Postgres for the audit trail, and OpenTelemetry for traces. The model is chosen per stage: a small, cheap model for classification and routing, a larger model for planning and final writing.

The rule I keep on my desk is simple: if a stage cannot fail safely, it is not a stage. It is a bug waiting for a customer.

## The five stages

### 1. Intake and classification

The first stage does not solve the problem. It decides what kind of problem exists and whether the system is allowed to touch it.

I parse the request into a typed object with fields like `intent`, `risk_level`, `required_tools`, and `missing_information`. A classifier with a strict schema returns one of a small set of intents. If confidence is below 0.80, the pipeline asks a clarifying question instead of guessing. If `risk_level` is high, it routes to a human queue before any tool runs.

This single gate removed a large share of bad runs in my systems. Agents are much better at planning once the task has been framed narrowly.

### 2. Plan

The planner receives the classified request and produces a plan with numbered steps, expected inputs, expected outputs, and a stop condition. I cap plans at six steps. Longer plans almost always mean the task should be split into separate jobs.

Each step must name a tool or a reasoning action. “Think about it” is not a step. “Search the knowledge base for refund policy sections matching order type” is a step.

I also require the planner to state what would make the plan invalid. For example: “If no order ID is found, stop and ask the user.” That line has saved me from many confident wrong actions.

### 3. Execute with bounded tools

Execution is where agents earn their reputation for chaos, so I keep it boring.

Each tool has a typed input schema, a timeout, and a retry policy. I use a default timeout of eight seconds and a maximum of two retries with exponential backoff. Tool outputs are validated before they enter state. If validation fails, the pipeline records the raw output, marks the step failed, and moves to review instead of feeding garbage forward.

I also keep a tool allowlist per intent. A billing agent cannot call the email-sending tool. A research agent cannot call the refund tool. This is not paranoia; it is the difference between an inconvenient error and a very expensive one.

### 4. Review

The reviewer is a separate model call with a different prompt and, ideally, a different model family. It receives the original request, the plan, and the collected evidence. It must answer three questions:

1. Did we complete the user’s actual goal?
