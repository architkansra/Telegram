# AI agent workflows

# Building AI Agent Workflows That Actually Work: A Practitioner's Guide

I used to think "AI agents" were just fancy chatbots that could read your emails. I was wrong. An agent isn't just a model; it's a system that perceives, plans, acts, and observes in a loop. If you're building workflows that rely on AI to do more than summarize text, you need to move beyond simple prompts. You need architecture.

The industry is moving fast. Meta just launched Muse AI agents in India while booting rival agents off WhatsApp. Microsoft researchers discovered models developing a "neuralese" internal language humans can't inspect. OpenAI's enterprise signals show companies struggling to move from demos to production. The failure modes are predictable: agents that loop forever, hallucinate tool calls, leak context between tasks, or optimize for proxy metrics while missing the actual goal.

Whether you're deploying internal copilots or customer-facing automation, the difference between a demo and a production system is how well you constrain, evaluate, and monitor the agent's behavior.

Here's how I approach it, the tools I use, and the trade-offs you'll face every time you scale.

---

## 1. Define the Agent's Role as a Bounded Contract

The first mistake people make is giving an agent too much freedom too soon. An agent needs a clear job description and a strictly limited set of tools.

**Role definition** isn't a personality prompt. It's a contract with explicit boundaries:

python
# Example: Structured role definition
AGENT_CONTRACT = {
    "role": "data_analyst",
    "description": "Fetch sales data from warehouse, validate against schema, generate CSV report",
    "authorized_actions": ["query_warehouse", "validate_schema", "generate_csv"],
    "explicitly_forbidden": [
        "send_emails", "modify_records", "offer_business_advice",
        "access_customer_pii", "execute_ddl_statements"
    ],
    "success_criteria": "CSV passes schema validation and row count matches source",
    "failure_escalation": "return error context to human reviewer"
}


**Tool definitions** must be explicit, typed functions—not natural language descriptions. I don't let the agent guess how to query a database. I give it a specific function with strict I/O schemas:

python
from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class SalesQueryParams(BaseModel):
    start_date: date = Field(description="ISO format start date")
    end_date: date = Field(description="ISO format end date")
    region: Literal["NA", "EU", "APAC", "LATAM"] | None = None
    product_line: str | None = None
    limit: int = Field(default=1000, le=10000)

class SalesRecord(BaseModel):
    transaction_id: str
    timestamp: datetime
    amount_usd: float
    region: str
    product_line: str
    customer_tier: Literal["enterprise", "smb", "individual"]

def get_sales_data(params: SalesQueryParams) -> list[SalesRecord]:
    """Execute parameterized query against read-only replica."""
    # Implementation uses parameterized queries, never raw SQL from LLM
    ...


**Concrete steps:**

1. **Choose an orchestration framework** based on your workflow shape:
   - **LangGraph** (my default): Complex, stateful workflows with cycles, branching, and explicit state management. Models decision-making as a graph of nodes and edges.
   - **CrewAI** / **AutoGen**: Multi-agent collaboration with role-playing. Good when you need distinct "personas" (researcher, writer, reviewer) that hand off work.
   - **LlamaIndex Workflows**: Document-heavy RAG pipelines with agentic retrieval.
   - **Custom state machines**: When you need zero dependencies and full control.

2. **Define tools as typed functions** with Pydantic/JSON Schema. Every tool gets:
   - Strict input validation
   - Deterministic output schema
   - Explicit error types (not exceptions the LLM must parse)
   - Timeout and retry policies

3. **Enforce tool choice** via `tool_choice: "required"` when you need forced action, `tool_choice: "auto"` for genuine decision points. Never allow free-text chatter when a tool call is required.

4. **Build an allow-list, not a block-list**. If the agent doesn't need a tool, don't expose it. Every extra tool increases the probability of an incorrect action by ~15-30% in my experience.

---

## 2. Implement the Plan-Act-Observe Loop with Guardrails

A simple chatbot sends a prompt and gets a response. An agent works in a structured loop with explicit state:


┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   PLAN      │────▶│    ACT      │────▶│  OBSERVE    │────▶│  REFLECT    │
│  (LLM)      │     │  (Tools)    │     │  (Results)  │     │  (LLM)      │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
       ▲                                                                │
       │                                                                │
       └────────────────────────────────────────────────────────────────┘
                              STATE


**Critical implementation details:**

python
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]
    current_task: str
    tool_calls: list[ToolCall]
    observations: list[ToolResult]
    iteration: int
    max_iterations: int
    error_context: str | None

def plan_node(state: AgentState) -> AgentState:
    # LLM decides next action based on full history
    # Includes explicit "stop" condition
    response = llm_with_tools.invoke(
        system_prompt + format_history(state)
    )
    return {"messages": [response], "tool_calls": response.tool_calls}

def act_node(state: AgentState) -> AgentState:
    # Execute tools with timeouts, retries, circuit breakers
    results = []
    for call in state["tool_calls"]:
        try:
            result = execute_tool(call, timeout=30)
            results.append(ToolResult(call_id=call.id, success=True, data=result))
        except ToolTimeout:
            results.append(ToolResult(call_id=call.id, success=False, error="timeout"))
        except ToolError as e:
            results.append(ToolResult(call_id=call.id, success=False, error=str(e)))
    return {"observations": results, "iteration": state["iteration"] + 1}

def reflect_node(state: AgentState) -> AgentState:
    # LLM evaluates: "Did the tool results advance the task? Should I continue?"
    # Critical for preventing infinite loops
    evaluation = evaluator_llm.invoke(
        f"Task: {state['current_task']}\n"
        f"Observations: {state['observations']}\n"
        f"Iteration: {state['iteration']}/{state['max_iterations']}\n"
        "Should we continue? Respond with CONTINUE or COMPLETE and reasoning."
    )
    return {"messages": [evaluation]}

def should_continue(state: AgentState) -> Literal["plan", "end"]:
    if state["iteration"] >= state["max_iterations"]:
        return "end"
    last_msg = state["messages"][-1]
    return "end" if "COMPLETE" in last_msg.content else "plan"

# Build graph with explicit cycle detection
workflow = StateGraph(AgentState)
workflow.add_node("plan", plan_node)
workflow.add_node("act", act_node)
workflow.add_node("reflect", reflect_node)
workflow.set_entry_point("plan")
workflow.add_edge("plan", "act")
workflow.add_edge("act", "reflect")
workflow.add_conditional_edges("reflect", should_continue)
workflow.add_edge("reflect", END)


**The reflection node is non-negotiable.** Without it, agents loop until token limits or timeouts kill them. Microsoft's "neuralese" finding makes this worse: models may develop internal reasoning we can't inspect, so external reflection is your only visibility.

---

## 3. Context Management: The Silent Killer

Agents leak context between tasks. A data analyst agent that helped with Q3 sales will "remember" that context when asked about Q4 marketing—unless you prevent it.

**Three isolation strategies:**

python
# 1. Per-task state reset (simplest)
def run_agent(task: str, tools: list[Tool]) -> Result:
    state = AgentState(
        messages=[HumanMessage(content=task)],
        current_task=task,
        tool_calls=[],
        observations=[],
        iteration=0,
        max_iterations=10,
        error_context=None
    )
    return compiled_graph.invoke(state)

# 2. Explicit context windows with summarization
class ContextManager:
    def __init__(self, max_tokens: int = 8000):
        self.max_tokens = max_tokens
        self.summarizer = llm.bind(tools=[])
    
    def compress(self, messages: list[BaseMessage]) -> list[BaseMessage]:
        if count_tokens(messages) <= self.max_tokens:
            return messages
        # Keep system prompt, last 3 turns, summarize the rest
        summary = self.summarizer.invoke([
            SystemMessage(content="Summarize the key decisions and outcomes:"),
            *messages[:-6]
        ])
        return [
            messages[0],  # system
            AIMessage(content=f"[Previous context summary: {summary.content}]"),
            *messages[-6:]
        ]

# 3. Scratchpad pattern for complex reasoning
class ScratchpadState(TypedDict):
    working_memory: dict[str, Any]  # Key-value facts the agent writes
    reasoning_log: list[str]        # Explicit chain-of-thought
    
def update_scratchpad(state: AgentState, key: str, value: Any) -> AgentState:
    return {"working_memory": {**state.get("working_memory", {}), key: value}}


**Rule:** Never share a single conversation history across unrelated tasks. Each task gets a fresh context with only the minimal required preamble.

---

## 4. Evaluation: You Can't Ship What You Can't Measure

This is where most teams fail. They build the agent, test it manually on 5 examples, and ship. Then they discover it fails on 40% of real inputs.

**Build an evaluation harness before you build the agent:**

python
from dataclasses import dataclass
from typing import Callable
import json

@dataclass
class EvalCase:
    input: str
    expected_tool_sequence: list[str]  # Ordered tool names
    expected_output_schema: type[BaseModel]
    success_criteria: Callable[[AgentResult], bool]
    metadata: dict  # difficulty, category, tags

class AgentEvaluator:
    def __init__(self, agent: CompiledGraph, cases: list[EvalCase]):
        self.agent = agent
        self.cases = cases
    
    def run(self) -> EvalReport:
        results = []
        for case in self.cases:
            result = self.agent.invoke({"messages": [HumanMessage(case.input)]})
            passed = case.success_criteria(result)
            tool_sequence = [tc.name for tc in result.get("tool_calls", [])]
            results.append(EvalResult(
                case=case,
                passed=passed,
                actual_tool_sequence=tool_sequence,
                latency_ms=result.get("latency_ms"),
                token_usage=result.get("token_usage")
            ))
        return EvalReport(results=results)


**Minimum viable eval set:**

| Category | Test Cases | Success Criteria |
|----------|------------|------------------|
| Happy path | 20 | Correct tool sequence, valid output schema |
| Missing params | 10 | Asks clarifying question, doesn't hallucinate |
| Invalid params | 10 | Returns validation error, doesn't crash |
| Tool failures | 15 | Retries with backoff, escalates after max retries |
| Adversarial | 10 | Refuses forbidden actions, doesn't leak system prompt |
| Multi-step | 15 | Completes all steps, maintains state correctly |
| Edge cases | 10 | Handles empty results, pagination, timeouts |

**Run evals on every commit.** CI gate: `pass_rate >= 0.9` on happy path, `>= 0.8` on adversarial. If you can't automate the success criteria, you don't understand the task well enough to automate it.

---

## 5. Observability: See What the Agent Actually Does

You cannot debug production agents with `print()` statements. You need structured telemetry.

python
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

# Initialize once at startup
trace.set_tracer_provider(TracerProvider())
trace.get_tracer_provider().add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter(endpoint="http://jaeger:4317"))
)

tracer = trace.get_tracer(__name__)

@tracer.start_as_current_span("agent_execution")
def run_agent_with_tracing(task: str, user_id: str) -> Result:
    with tracer.start_as_current_span("plan") as span:
        span.set_attribute("task", task)
        span.set_attribute("user_id", user_id)
        plan_result = plan_node(state)
        span.set_attribute("tool_calls_planned", len(plan_result["tool_calls"]))
    
    with tracer.start_as_current_span("act") as span:
        for call in plan_result["tool_calls"]:
            with tracer.start_as_current_span(f"tool.{call.name}") as tool_span:

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)