# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I've spent the last two years wiring up agent pipelines for everything from customer support triage to code review automation. Most tutorials show you a clean diagram with three boxes and arrows. Reality looks different.

## What an Agent Pipeline Actually Is

An agent pipeline is a sequence of specialized LLM calls where each step's output feeds the next step's input. That's it. The complexity lives in the handoffs, the error handling, and the observability.

My typical pipeline has 4-7 stages. Here's a real one I run for processing inbound support tickets:

1. **Classification** — routes to billing, technical, account, or spam
2. **Context enrichment** — pulls customer history, plan details, recent tickets
3. **Draft response** — generates reply using relevant knowledge base articles
4. **Fact-check** — verifies claims against current docs and API specs
5. **Tone pass** — adjusts for customer sentiment and brand voice
6. **Human review gate** — escalates if confidence < 0.82 or policy triggers fire
7. **Send or queue** — delivers via Intercom or assigns to agent

Each stage is a separate prompt with its own model, temperature, and retry logic.

## The Tools I Actually Use

**Orchestration:** LangGraph for stateful graphs, but I've also built production pipelines with plain Python + asyncio. LangGraph wins when you need cycles, human-in-the-loop, or complex branching.

**Models per stage:**
- Classification: `gpt-4o-mini` at temperature 0.1 — fast, cheap, deterministic
- Context enrichment: function calling to Postgres + Redis, no LLM needed
- Draft response: `gpt-4o` at 0.3 with 15-shot examples
- Fact-check: `claude-3.5-sonnet` at 0.0 — better at precise verification
- Tone pass: `gpt-4o-mini` at 0.4 with style guide in system prompt

**Observability:** LangSmith for tracing, but I mirror critical metrics to Datadog. Every pipeline run logs: stage latency, token counts, model used, confidence scores, and whether human review triggered.

**Evaluation:** I run a golden set of 200 labeled tickets through the full pipeline weekly. Regression catches drift before customers do.

## Concrete Numbers From Production

- **End-to-end latency:** 2.3s median (p95: 4.1s) for 5-stage pipeline
- **Cost per ticket:** $0.018 blended across models
- **Automation rate:** 73% of tickets resolve without human touch
- **Hallucination rate on fact-check stage:** 0.8% (measured against golden set)
- **Human review trigger rate:** 27% — mostly low confidence, not policy violations

The fact-check stage catches 94% of draft-stage hallucinations. That stage alone justifies its cost.

## The Pattern That Saves Me: Structured Outputs Everywhere

Every stage returns typed Pydantic models. Not JSON strings — actual validated objects.

```python
class ClassificationResult(BaseModel):
    category: Literal["billing", "technical", "account", "spam"]
    confidence: float = Field(ge=0, le=1)
    reasoning: str
    suggested_priority: Literal["low", "normal", "high", "urgent"]
```

This means the context enrichment stage *knows* it gets a `ClassificationResult`, not "some dict." Type errors become CI failures, not 3am pages.

## One Honest Trade-off

**Latency vs. quality is real, and you can't optimize both simultaneously.**

I've tried parallelizing stages. The fact-check *needs* the draft. The tone pass *needs* the fact-checked version. You can run classification and context enrichment in parallel (saves ~400ms), but the critical path stays sequential.

I accept 2.3s median latency because pushing to 1.5s would mean dropping the fact-check stage — and that stage prevents the exact failures that destroy trust. The trade-off is deliberate: slower but reliable beats fast and wrong.

## What I'd Tell My Past Self

1. **Start with the evaluation set.** Build the golden 200 before writing a single prompt. You'll know immediately when a change regresses.
2. **Invest in the human review gate early.** The UI for reviewers matters more than the agent logic. If reviewers can't see *why* the pipeline made a decision, they'll override correctly 60% of the time and incorrectly 40%.
3. **Version your prompts like code.** Git tags for prompt versions, linked to evaluation runs. `prompt-v3.2` produced 73% automation. `prompt-v3.3` dropped to 68%. Rollback takes 30 seconds.
4. **Monitor confidence calibration, not just accuracy.** A model that's 90% accurate but 99% confident on its errors is dangerous. One that's 85% accurate and well-calibrated is usable.

## The Pipeline Template I Copy

Every new pipeline starts from this skeleton:

```
├── pipeline/
│   ├── __init__.py
│   ├── graph.py           # LangGraph definition
│   ├── stages/
│   │   ├── classify.py
│   │   ├── enrich.py
│   │   ├── draft.py
│   │   ├── verify.py
│   │   └── tone.py
│   ├── models.py          # All Pydantic models
│   ├── prompts/           # .txt files, version controlled
│   └── eval/
│       ├── golden_set.jsonl
│       └── run_eval.py
├── tests/
│   ├── test_stages.py
│   └── test_graph.py
└── pyproject.toml
```

Stages are pure functions: `input_model -> output_model`. The graph wires them. Tests mock the LLM calls. Evaluation runs the real thing.

---

*This runs in production. The numbers are from last month's actual metrics. The trade-off is the one I live with every deploy.*
