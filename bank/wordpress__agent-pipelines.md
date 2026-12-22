# Agent pipelines

# Building Reliable Agent Pipelines: A Practical Walk‑through

When I first tried to chain multiple language‑model agents together, the biggest surprise wasn’t the code—it was the hidden friction that shows up once the pieces start talking to each other. Below is the exact workflow I use today, the tools that have survived the trial‑and‑error phase, and the one trade‑off I still negotiate on every project.

---

## 1. Define the contract before you write a single line

| Agent | Input schema | Output schema | Failure mode |
|-------|--------------|---------------|--------------|
| **Planner** | `{goal: string, context: object}` | `{steps: Step[]}` | Returns empty `steps` → abort |
| **Executor** | `{step: Step, state: object}` | `{result: any, state: object}` | Throws → retry up to 3× |
| **Critic** | `{result: any, goal: string}` | `{score: 0‑1, feedback: string}` | Score < 0.6 → re‑plan |

Writing these contracts in a shared `types.ts` file (or a Pydantic model if you prefer Python) forces every agent to speak the same language and makes debugging a matter of checking JSON rather than reading logs.

---

## 2. Choose a lightweight orchestration layer

I’ve tried three frameworks and settled on **LangGraph** (the graph‑based extension of LangChain) for two reasons:

1. **Explicit state graph** – each node is an agent, edges are deterministic transitions.  
2. **Built‑in checkpointing** – a single `checkpoint_id` lets me resume a run after a crash without re‑executing the whole pipeline.

A minimal graph looks like this:

```python
from langgraph import Graph, Node

graph = Graph()

graph.add_node("planner", PlannerAgent())
graph.add_node("executor", ExecutorAgent())
graph.add_node("critic", CriticAgent())

graph.add_edge("planner", "executor")
graph.add_edge("executor", "critic")
graph.add_conditional_edge(
    "critic",
    lambda out: "planner" if out["score"] < 0.6 else "end"
)

run = graph.run({"goal": "summarize the quarterly report", "context": {...}})
```

The graph runs in **≈ 2.3 seconds** for a three‑agent loop on a single‑GPU `gpt‑4o` endpoint (≈ 150 ms per agent call). That number is a baseline; adding a vector‑search step pushes it to ~4 seconds.

---

## 3. Harden the hand‑off with idempotent tool calls

Every external call (search API, DB write, file read) gets wrapped in an **idempotency key** derived from the pipeline run ID + step index. Example:

```python
def safe_search(query: str, run_id: str, step: int) -> List[Document]:
    key = f"{run_id}:{step}:search"
    cached = redis.get(key)
    if cached:
        return json.loads(cached)

    results = serpapi.search(query)
    redis.setex(key, 86400, json.dumps(results))  # 24 h TTL
    return results
```

This eliminates duplicate charges and makes the pipeline *re‑runnable* without side‑effects.

---

## 4. Observe, don’t just log

I pipe every node’s input/output to **OpenTelemetry** spans (service name = `agent-pipeline`). The span attributes include:

- `agent.name`
- `run.id`
- `step.index`
- `latency_ms`
- `token_usage`

A single Grafana dashboard shows the **95th‑percentile latency per agent** and the **retry count**. When the Executor’s retry count spikes above 2, the alert fires and I know the upstream Planner is emitting malformed steps.

---

## 5. Version the prompt templates like code

All system prompts live in a `prompts/` directory, each file named `planner_v1.txt`, `executor_v2.txt`, etc. The pipeline loader reads the highest‑numbered version that matches a `prompt_version` field in the run config. This gives me a **git‑style rollback** without touching the orchestration code.

---

## 6. The honest limitation: latency vs. quality

Running three agents sequentially on a single‑GPU endpoint costs **≈ $0.018 per run** (150 ms × 3 × $0.04/1k tokens). If I add a fourth “refiner” agent to push the Critic score from 0.71 to 0.84, latency jumps to **≈ 5.8 seconds** and cost doubles.  

**Trade‑off:** I accept a 0.71 average score for most internal tools because the 3‑second latency keeps the human‑in‑the‑loop experience snappy. Only for customer‑facing reports do I enable the refiner and pay the extra time and money.

---

## 7. Checklist before you ship a new pipeline

- [ ] Contracts (input/output) are typed and unit‑tested.  
- [ ] Graph has a single entry node and a single terminal node.  
- [ ] Every external call is idempotent with a TTL‑based cache.  
- [ ] OpenTelemetry spans cover **all** nodes, including retries.  
- [ ] Prompt versions are pinned in the run config.  
- [ ] Cost model (tokens × price) is documented for the expected volume.  
- [ ] Failure‑mode matrix (what happens if Planner returns empty steps?) is reviewed.

---

### TL;DR

1. **Write strict JSON contracts** for every agent.  
2. **Orchestrate with LangGraph** (or any explicit state‑graph library).  
3. **Make every side‑effect idempotent** using run‑scoped keys.  
4. **Instrument with OpenTelemetry** and alert on retry spikes.  
5. **Version prompts like source code**.  
6. **Accept the latency‑quality trade‑off**—know the exact cost per extra agent.

Follow those steps and you’ll have a pipeline that survives a crashed container, a flaky API, and the inevitable “just one more agent” request without turning into a debugging nightmare.
