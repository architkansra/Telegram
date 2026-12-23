# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six weeks last year rebuilding a customer-support assistant three times before it stopped hallucinating refund policies. The difference between the first attempt and the third wasn't the model — it was the workflow around it. An AI agent is just a loop: observe, decide, act, repeat. Most teams I've watched fail treat that loop like a chatbot with extra steps. Here's what I've learned shipping agent workflows in production.

## What an agent workflow actually is

A plain LLM call takes input and returns output. An agent adds a loop: the model inspects the current state, picks a tool, observes the result, and decides whether to act again or stop. My simplest production agent has five steps and two tools. My most complex has fourteen steps and eleven tools. The gap between those two numbers is where most of the engineering lives.

The core components I always define explicitly:

- **State**: a typed object holding the conversation, tool results, and any intermediate decisions. I use a dataclass in Python with explicit fields, not a loose dict. Loose dicts drift.
- **Tools**: functions with JSON schemas. I cap at roughly eight tools per agent. Beyond that, tool selection accuracy drops measurably.
- **Decision policy**: the prompt that tells the model when to stop, when to retry, and when to escalate to a human.
- **Termination rules**: a hard step limit (I use twelve) plus a token budget (I use 40,000 tokens per run).

## The architecture I actually use

I've tried single-agent and multi-agent designs. Single-agent with good tools wins more often than people expect. Multi-agent shines when tasks decompose cleanly into independent subtasks with different expertise.

My default stack:

- **Orchestration**: LangGraph for stateful flows with branches and retries. I've also used CrewAI for simpler role-based pipelines. LangGraph gives me more control; CrewAI gets me to a prototype faster.
- **Model routing**: a fast model (I use a small, cheap one) for tool selection and routing, a stronger model for final synthesis. This roughly halves cost versus running everything through the strongest model.
- **Memory**: short-term is the conversation window. Long-term is a vector store queried only when the agent explicitly calls a `search_memory` tool. I never auto-inject memory — it bloats context and degrades decisions.
- **Observability**: every run logs each step, tool call, latency, and token usage. Without this, debugging is guesswork.

## A concrete workflow example

Take a support-ticket triage agent. Input: a ticket. Output: either a drafted reply, a refund action, or an escalation.

The steps:

1. Classify intent (billing, technical, account).
2. Fetch relevant account data via a `get_account` tool.
3. Search the knowledge base via a `search_kb` tool, top three results.
4. Decide: reply, refund, or escalate.
5. If refund: validate against policy tool, then call `issue_refund` with the approved amount.
6. Draft response grounded in retrieved KB snippets.
7. Human review gate for refunds over a threshold.

The refund threshold is $50 in my setup. Anything above goes to a human. This single rule cut erroneous refunds to near zero.

## Failure modes I've hit

**Tool sprawl.** I once gave an agent twenty-three tools. Tool selection accuracy collapsed. Trimmed to six. Accuracy recovered. If a tool isn't used in twenty runs, delete it.

**Silent loops.** The agent calls the same tool repeatedly with slightly different arguments. I fixed this by tracking tool-call hashes in state and forcing a stop after three identical calls.

**Context rot.** Long conversations degrade the model's focus. I summarize tool results aggressively — keep only the fields the decision needs, drop raw payloads.

**Over-trusting outputs.** I never let an agent's final answer reach a user without a validation step. For structured outputs, I parse against a schema and retry on failure up to twice.

## Measuring whether it works

I track three numbers:

- **Task success rate**: did the agent complete the goal? I define this per workflow with explicit acceptance criteria.
- **Cost per successful run**: total tokens divided by successful runs. My support triage agent runs about $0.04 per successful task.
- **Human escalation rate**: percentage of runs that hit a human. Too low means the agent is overconfident; too high means it's underperforming. I target 10–20%.

## The trade-off I keep hitting

Every gain in autonomy costs control. More agent steps means more capability and more variance. The honest limitation: agent workflows are harder to test than traditional code because outputs are probabilistic. I mitigate with evaluation sets of fifty to one hundred labeled cases run on every change, plus human review of a random sample weekly. That doesn't make it deterministic. It makes the variance visible and bounded.

If you're starting out, build one tool, one loop, one clear stop condition. Ship that. Complexity earns its place only when the simple version fails at something specific.
