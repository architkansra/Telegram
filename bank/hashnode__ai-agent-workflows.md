# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I've spent the last two years wiring up agent systems for everything from code review automation to content pipelines. Most tutorials show you a clean diagram with three boxes and arrows. Reality looks different: retry logic, token budgets, and the particular hell of debugging non-deterministic output at 2 AM.

Here's what I've learned building workflows that run in production.

## The Architecture That Held Up

My current stack: a lightweight orchestrator (I wrote my own, ~400 lines of Python), a vector store for context retrieval, and a small fleet of specialized agents. Each agent has one job—summarize, extract, transform, validate—and they pass structured JSON between steps.

**Concrete example:** A PR review pipeline that processes ~200 PRs/week across three repos.

```
PR opened → fetch diff → chunk by file → parallel analyze (security, style, logic) 
→ aggregate findings → format comment → post via GitHub API
```

The orchestrator handles retries with exponential backoff (max 3 attempts), dead-letter queues for permanent failures, and a simple SQLite log for debugging. No LangChain, no AutoGen, no framework overhead. The whole thing runs on a $20/month VPS.

## Token Budgeting Is Your Real Constraint

I allocate tokens per step like a budget. The analyzer agents get 4,000 tokens each (input + output). The aggregator gets 8,000. If a diff exceeds the chunk size, it splits and processes in parallel—then the aggregator merges.

**Hard numbers from production:**
- Average PR: 3.2 API calls, ~$0.04
- 95th percentile: 12 calls, ~$0.18
- Monthly cost: ~$35 for all three repos
- False positive rate: ~12% (mostly style nits on generated code)

The trade-off I accept: I cap context at the file level. The agent doesn't see the whole repo. It misses cross-file issues—circular imports, API contract drift, shared state bugs. I tried full-repo context once. Cost jumped 8x and latency hit 4 minutes. Not worth it for automated review.

## Structured Output Or Bust

Every agent returns typed JSON. Not "here's my analysis." This:

```json
{
  "findings": [
    {
      "file": "auth/middleware.go",
      "line": 42,
      "severity": "warning",
      "category": "security",
      "message": "JWT validation accepts 'none' algorithm",
      "suggestion": "Explicitly reject alg=none in parser config"
    }
  ],
  "tokens_used": 1847,
  "confidence": 0.91
}
```

The validator agent rejects anything that doesn't parse. Failed validations go to the dead-letter queue with the raw response attached. I review the queue weekly—usually 2-3 items, mostly model hallucinations on unusual code patterns.

## The One Thing I'd Change

**Parallelization is a trap for dependent steps.**

I initially ran all analyzers in parallel. Security, style, logic—all at once. Seemed efficient. But the logic analyzer often needs context the security analyzer produces (e.g., "this function is an auth boundary"). Running them sequentially with context passing cut false negatives by ~30% but doubled latency.

Now I run security first (fastest, highest impact), feed its findings to logic, run style in parallel with logic. It's a DAG, not a flat parallel map. The orchestrator handles the dependency graph. Added ~150 lines of code. Worth it.

## What Runs Without Me

The pipeline has been hands-off for 8 months. I check the dead-letter queue monthly. I update the system prompts quarterly when the model version changes. That's it.

The limitation I'm honest about: this works because the task is *bounded*. Code review has clear inputs, clear outputs, and objective correctness criteria. I wouldn't use this architecture for open-ended research, creative writing, or anything requiring sustained multi-turn reasoning. The context window and error accumulation break down past ~5-6 hops.

---

**If you're starting:** Pick one repetitive, high-volume task. Write the orchestrator yourself. Use structured output from day one. Log everything. The framework will teach you what you actually need—and what you don't.
