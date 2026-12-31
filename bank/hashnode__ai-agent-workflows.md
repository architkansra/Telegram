# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years putting agent-based systems into production across three different teams. Most tutorials show you a clean LangChain chain that works on the happy path. Reality is messier. Here's what I've learned the hard way.

## The Architecture That Survives Contact with Reality

The pattern that keeps working for me: **orchestrator + specialized workers + deterministic fallback**.

```
User Request → Orchestrator → [Worker A, Worker B, Worker C] → Aggregator → Response
                    ↓
            Fallback Router (deterministic)
```

The orchestrator doesn't reason. It classifies. It routes. It handles timeouts. The workers do one thing well. The aggregator stitches results together. When anything fails, the fallback router serves a cached or rule-based response.

### Concrete Stack Choices

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | Temporal.io | Durable execution, built-in retries, visibility |
| Workers | LangGraph + custom Python | Stateful graphs, human-in-the-loop checkpoints |
| Fallback | Redis + Jinja2 templates | Sub-50ms deterministic responses |
| Observability | LangSmith + Datadog | Trace every decision, not just final output |

## A Real Workflow: Automated PR Review

Here's a pipeline that processes ~200 PRs/day across our repos:

**Step 1: Classification (deterministic)**
```python
def classify_pr(pr_diff: str) -> PRType:
    # Regex + file patterns, 100% reliable, <5ms
    if "migration" in pr_diff.lower() and "alembic" in pr_diff:
        return PRType.DATABASE_MIGRATION
    if any(f.endswith(".tf") for f in changed_files):
        return PRType.TERRAFORM
    # ... 12 more rules
    return PRType.GENERAL
```

**Step 2: Specialist Workers (agentic, with guards)**
```python
# Each worker has a 30s timeout, 2 retries, circuit breaker at 5 failures/min
@worker(timeout=30, retries=2, circuit_breaker=5)
def security_reviewer(pr: PR) -> ReviewResult:
    prompt = SECURITY_PROMPT_TEMPLATE.render(pr=pr)
    response = llm.invoke(prompt, stop=["</review>"])
    return parse_structured_output(response)  # Pydantic model
```

**Step 3: Aggregation (deterministic merge)**
```python
def merge_reviews(results: List[ReviewResult]) -> FinalReview:
    # Deduplicate by file:line, severity weighting, conflict resolution
    critical = [r for r in results if r.severity == "CRITICAL"]
    if critical:
        return FinalReview(status="BLOCK", findings=critical)
    # ... merge logic
```

**Step 4: Fallback (always works)**
```python
def fallback_review(pr: PR) -> FinalReview:
    # Static analysis + linting rules, zero LLM calls
    findings = run_bandit(pr) + run_semgrep(pr) + run_custom_rules(pr)
    return FinalReview(status="WARN" if findings else "PASS", findings=findings)
```

## Numbers That Matter

- **Latency**: P50 12s, P99 45s (including fallback path)
- **Cost**: ~$0.03/PR average, spikes to $0.12 on complex refactors
- **Accuracy**: 87% precision on security findings vs. 94% for human reviewers
- **Availability**: 99.97% (fallback handles LLM outages invisibly)

## The Honest Limitation

**Agents cannot reliably self-correct on multi-step reasoning tasks.**

I've tried every framework's "reflection" pattern. ReAct, Reflexion, self-consistency sampling — they improve single-step accuracy but compound errors on 5+ step chains. The error rate goes from ~3% per step to ~15% by step 5 because each step's output distribution shifts.

My workaround: **break complex tasks into independent parallel workers**, then merge deterministically. A 7-step sequential agent becomes 3 parallel 2-step workers + 1 merge step. Error rate drops to ~6% end-to-end.

## What I'd Tell My Past Self

1. **Invest in the fallback first**. Build the deterministic version. Make it good enough to ship. Then layer agents on top for the 20% of cases where rules fail.

2. **Trace everything, not just outputs**. Log the prompt, the raw completion, the parsed result, the validation errors. You'll debug production issues in LangSmith, not your IDE.

3. **Version your prompts like code**. Git history for prompt templates. A/B test in production with feature flags. Roll back in 30 seconds when a prompt regression slips through.

4. **Human-in-the-loop is a feature, not a failure**. The best workflows escalate to a reviewer with context, not an error message. Build the escalation UI before you think you need it.

## The Template I Copy-Paste

Every new agent workflow starts from this skeleton:

```python
# workflows/base.py
class AgentWorkflow:
    def __init__(self, fallback: Callable, workers: Dict[str, Worker]):
        self.fallback = fallback
        self.workers = workers
    
    async def execute(self, input: Input) -> Output:
        classification = self.classify(input)
        worker = self.workers.get(classification, self.fallback)
        
        try:
            result = await worker.run(input)
            return self.validate(result)
        except (TimeoutError, ValidationError, CircuitOpen) as e:
            logger.warning(f"Worker {classification} failed: {e}")
            return await self.fallback(input)
```

Copy. Paste. Fill in `classify`, `workers`, `fallback`, `validate`. Ship.

---

The systems that survive aren't the cleverest. They're the ones where the fallback path has been battle-tested, the observability tells you *why* it fell back, and the team trusts it enough to sleep through the on-call rotation.
