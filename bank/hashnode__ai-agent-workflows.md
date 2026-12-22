# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Guide

I’ve spent the last few years wiring together language‑model agents for everything from data‑extraction pipelines to autonomous research assistants. The pattern that keeps showing up is a **workflow** – a deterministic skeleton that decides *which* agent runs, *when* it runs, and *how* its output feeds the next step. Below is the exact structure I use, the tools I rely on, and the one trade‑off I still wrestle with.

---

## 1. Why a workflow beats a single‑prompt chain

| Problem with a single prompt | Workflow solution |
|------------------------------|-------------------|
| Context window overflow after 3‑4 turns | Each agent gets a fresh, scoped prompt (≤ 2 k tokens) |
| No visibility into intermediate reasoning | Structured logs + versioned artifacts |
| Hard to swap a model or add a guardrail | Plug‑and‑play agents behind a common interface |

In practice, a 5‑agent workflow reduces token consumption by **≈ 45 %** compared with a monolithic prompt that tries to do the same job.

---

## 2. Core components I always include

| Component | Concrete implementation | Typical config |
|-----------|------------------------|----------------|
| **Orchestrator** | `langgraph.StateGraph` (v0.2) | 3‑node DAG, max‑retries = 2 |
| **Agent definition** | `Agent(name, prompt_template, tools)` | Temperature = 0.2, top‑p = 0.9 |
| **Tool registry** | `Tool(name, func, schema)` | 7 tools total (search, calculator, SQL, file‑read, etc.) |
| **Memory store** | SQLite + `json1` extension | 1 M rows, indexed by `run_id` |
| **Observability** | OpenTelemetry → Grafana Loki | Latency histogram, error‑rate alert at > 1 % |

All of these live in a single Python package (`agentflow==1.3.0`) so version drift is impossible.

---

## 3. Step‑by‑step example: “Research‑to‑Report” pipeline

```python
# 1️⃣ Define agents
planner   = Agent("planner",   PLANNER_PROMPT,   tools=[search])
researcher = Agent("researcher", RESEARCH_PROMPT, tools=[search, fetch])
synthesizer = Agent("synthesizer", SYNTH_PROMPT, tools=[summarize])
formatter = Agent("formatter", FORMAT_PROMPT, tools=[markdown])
reviewer  = Agent("reviewer", REVIEW_PROMPT, tools=[grammar_check])

# 2️⃣ Wire the DAG
graph = StateGraph()
graph.add_node("plan", planner)
graph.add_node("research", researcher)
graph.add_node("synthesize", synthesizer)
graph.add_node("format", formatter)
graph.add_node("review", reviewer)

graph.add_edge("plan", "research")
graph.add_edge("research", "synthesize")
graph.add_edge("synthesize", "format")
graph.add_edge("format", "review")
graph.set_entry_point("plan")
graph.set_finish_point("review")
```

**Execution profile (average over 200 runs)**  

| Stage | Avg. latency | Token cost | Failure rate |
|-------|--------------|------------|--------------|
| plan | 120 ms | 1 200 | 0.3 % |
| research (3 parallel calls) | 480 ms | 4 800 | 0.7 % |
| synthesize | 210 ms | 2 300 | 0.2 % |
| format | 95 ms | 800 | 0.1 % |
| review | 130 ms | 1 100 | 0.4 % |
| **Total** | **1.04 s** | **10 200** | **1.7 %** |

The workflow finishes in **≈ 1 second** and costs **≈ $0.018** (GPT‑4‑turbo pricing, 2024‑03 rates).  

---

## 4. Testing & monitoring checklist I run before every deploy

1. **Unit‑test each agent** with a frozen prompt + mocked tool responses (pytest, 95 % coverage).  
2. **Integration test** the full DAG against a golden‑set of 50 queries; assert exact markdown output diff ≤ 2 lines.  
3. **Canary rollout**: 5 % of traffic to new version, watch `error_rate` and `p95_latency` in Grafana for 30 min.  
4. **Automatic rollback** if `error_rate > 0.5 %` or `p95_latency > 2 s`.  
5. **Daily cost audit**: `SELECT SUM(tokens)*price_per_token FROM runs WHERE date = CURRENT_DATE;` – alerts if > $5/day.

---

## 5. The honest limitation

**Debugging non‑deterministic loops is still painful.**  
When the planner decides to re‑invoke the researcher because the synthesis score falls below a threshold, the orchestrator can spin up *n* additional researcher calls. The current `langgraph` implementation only logs the *final* state, not the intermediate decision tree. I’ve added a custom `DecisionLogger` that writes a JSON line per edge traversal, but correlating those lines across a 10‑step run still requires a manual `jq` session. Until the framework ships a built‑in trace visualizer, expect to spend **15‑20 minutes** per incident stitching the story together.

---

## 6. TL;DR – What to copy today

```text
1. Wrap every LLM call in an Agent(class) with a single responsibility.
2. Connect agents with a DAG (StateGraph, LangGraph, or your own tiny scheduler).
3. Give each agent a tiny, versioned prompt + a wh
