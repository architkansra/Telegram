# AI agent workflows

# Designing Reliable AI Agent Workflows: A Practitioner’s Playbook  

I’ve spent the last few years stitching together autonomous agents for everything from data‑enrichment pipelines to customer‑support triage. The pattern that keeps surfacing is a small set of repeatable stages—each with a clear contract, a measurable budget, and a fallback plan. Below is the exact workflow I use, the tools that make it tick, and the one trade‑off I still wrestle with.

---

## 1. Define the Goal as a Testable Specification  

| Element | What I Write Down | Why It Matters |
|---------|-------------------|----------------|
| **Objective** | “Extract all product‑feature mentions from 10 k support tickets and output a CSV with ticket‑id, feature, sentiment.” | Gives every downstream agent a single source of truth. |
| **Success Metric** | ≥ 95 % recall, ≤ 5 % false‑positive rate on a held‑out 500‑ticket sample. | Turns “good enough” into a number I can automate. |
| **Budget** | ≤ $0.12 per 1 k tokens (GPT‑4‑Turbo) + ≤ $0.02 per 1 k tokens for the embedding model. | Keeps the experiment financially bounded. |

I store this spec in a `spec.yaml` that every agent reads at start‑up. If the spec changes, the whole pipeline re‑validates automatically.

---

## 2. Choose the Agent Framework and Lock Versions  

| Framework | Version (locked) | Reason |
|-----------|------------------|--------|
| **LangChain** | `0.2.13` | Mature prompt‑template system, easy to swap LLMs. |
| **CrewAI** | `0.4.1` | First‑class support for multi‑agent orchestration and shared memory. |
| **OpenAI SDK** | `1.23.0` | Stable streaming API for token‑level cost tracking. |

All dependencies live in a `requirements.txt` pinned to exact hashes. Docker builds the same image every time—no “works on my machine” surprises.

---

## 3. Build the Agent Graph (3‑Agent Pattern)  

```
+----------------+      +----------------+      +-----------------+
|  Extractor     | ---> |  Normalizer    | ---> |  Validator      |
|  (LLM + tools) |      |  (deterministic) |   |  (rule‑based)   |
+----------------+      +----------------+      +-----------------+
```

### 3.1 Extractor  
* **Prompt** – a 1,200‑token system prompt that enumerates the feature taxonomy (≈ 150 entries).  
* **Tools** – `tiktoken` for token counting, `retry` decorator (max 3 attempts, exponential back‑off).  
* **Output** – JSON lines: `{ticket_id, feature, raw_span, confidence}`.

### 3.2 Normalizer  
* Pure Python, no LLM calls.  
* Maps raw spans to canonical feature IDs, lower‑cases, strips punctuation.  
* Emits a Parquet file partitioned by `feature_id` for downstream analytics.

### 3.3 Validator  
* Rule‑engine (≈ 30 `if/else` checks) that flags:  
  * duplicate feature per ticket  
  * confidence < 0.6  
  * unknown feature IDs  
* Writes a `validation_report.json` with counts and a list of ticket IDs that need human review.

---

## 4. Cost & Latency Guardrails  

| Guardrail | Implementation | Threshold |
|-----------|----------------|-----------|
| **Token budget per ticket** | `tiktoken` count inside Extractor | ≤ 1,500 tokens |
| **Wall‑clock per batch (1 k tickets)** | `time.perf_counter` around the whole graph | ≤ 45 seconds |
| **Error‑rate** | Validator’s `error_count / total` | ≤ 2 % |

If any guardrail trips, the orchestrator (CrewAI’s `ProcessManager`) pauses the run, writes a `guardrail_alert.log`, and sends a Slack webhook. I can then decide to retry, downgrade the model, or expand the spec.

---

## 5. Observability Stack (Zero‑Vendor‑Lock)  

| Layer | Tool | What I Capture |
|-------|------|----------------|
| **Logs** | `structlog` → JSON → Loki | Prompt, token usage, tool calls |
| **Metrics** | Prometheus client → Pushgateway | Latency, token cost, guardrail hits |
| **Traces** | OpenTelemetry → Jaeger | End‑to‑end flow per ticket |
| **Dashboard** | Grafana (pre‑built panels) | Real‑time cost per 1 k tickets, recall trend |

All exporters run as sidecars in the same Kubernetes pod, so the stack works on any cluster without a SaaS contract.

---

## 6. Continuous Evaluation Loop  

1. **Nightly** – Pull the latest 500‑ticket hold‑out set from the data lake.  
2. **Run** the full graph in “eval” mode (no writes to production tables).  
3. **Compare** recall/precision against the spec.  
4. **If** recall drops > 1 % → open a GitHub issue tagged `model‑drift`.  
5. **When** the issue is resolved → bump the `spec.yaml` version, rebuild the Docker image, and promote via ArgoCD.

This loop has caught two silent regressions (a tokenizer update and a taxonomy change) before they hit production.

---

## 7. The Honest Trade‑off  

**Latency vs. Determinism** – The Extractor’s LLM call is the only non‑deterministic step. I can shrink latency by switching to a smaller model (e.g., `gpt-3.5-turbo`), but recall drops 3–4 % on the hold‑out set. Keeping the larger model preserves quality but adds ~12 seconds per 1 k tickets. In practice I run the large model for the nightly evaluation and the smaller model for the high‑throughput daytime pipeline, accepting a modest quality dip during peak hours
