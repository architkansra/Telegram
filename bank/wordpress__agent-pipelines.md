# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I spent six months last year debugging a pipeline that looked perfect on paper. Three agents—researcher, writer, editor—passing context back and forth. The demo worked beautifully. Then I fed it real client work and watched it hallucinate citations, forget constraints from step one, and occasionally output the raw prompt template instead of the response.

That pipeline now runs five days a week processing 200+ articles a month. Here's what I learned the hard way.

## The Architecture That Survived

**Three agents, one orchestrator, zero shared global state.**

```
Orchestrator → Researcher → Writer → Editor → Output
     ↑                                    │
     └────────────── Feedback ────────────┘
```

Each agent is a separate LLM call with its own system prompt, temperature, and context window. The orchestrator handles routing, retries, and the feedback loop. No agent knows about the others—it only sees its input and produces its output.

**Tools I use:** LangChain for orchestration (version 0.1.x, not 0.2—breaking changes burned me twice), GPT-4o for writer/editor, Claude 3.5 Sonnet for researcher (better at following "don't make things up" instructions), PostgreSQL for logging every step with full input/output/context.

## Concrete Configuration

**Researcher agent:**
- Temperature: 0.1
- Max tokens: 2,000
- System prompt includes: "You are a fact-checker. If you cannot verify a claim from the provided sources, say 'unverified' rather than guessing."
- Tool: Tavily API (max 5 results, search depth "advanced")
- Output format: JSON with fields `claims`, `sources`, `unverified_items`

**Writer agent:**
- Temperature: 0.7
- Max tokens: 4,000
- Receives: researcher output + original brief + style guide (stored as vector embeddings, retrieved via pgvector)
- System prompt: 1,200 words covering voice, formatting rules, CTA placement, internal link patterns
- Output: Markdown with `[TODO: verify]` tags for any claim not in researcher's verified list

**Editor agent:**
- Temperature: 0.2
- Max tokens: 3,000
- Receives: writer output + researcher output + brand checklist (17 items, stored as JSON)
- Performs: fact alignment check, brand voice compliance, formatting pass, SEO element verification
- Output: Final markdown + `issues_found` array

**Orchestrator logic:**
1. Run researcher, capture output + latency + token count
2. If `unverified_items` > 3, retry researcher once with stricter prompt
3. Run writer, capture output
4. Run editor, capture output + `issues_found`
5. If `issues_found` contains "factual_mismatch" or "missing_citation", loop back to researcher (max 2 loops)
6. If loops exhausted, flag for human review and save full trace

## Numbers That Matter

- **Average pipeline latency:** 47 seconds (researcher 12s, writer 22s, editor 13s)
- **Cost per article:** $0.31 (GPT-4o: $0.18, Claude: $0.09, Tavily: $0.04)
- **Human review rate:** 8% of runs (down from 34% before the editor agent)
- **Hallucination catch rate:** Editor catches 91% of researcher hallucinations in testing
- **Token usage per run:** ~18,000 total (researcher 4.2k, writer 8.1k, editor 5.7k)

## The Feedback Loop That Reduced Rewrites

The orchestrator doesn't just pass data forward. It passes *failures* backward.

When the editor flags "claim in paragraph 3 contradicts source 2," the orchestrator sends that specific error to the researcher with the instruction: "Source 2 says X. Your output said Y. Re-verify and correct." The researcher then outputs a corrected claim set. The writer re-runs with the corrected claims. This happens automatically—no human in the loop unless it fails twice.

I log every loop iteration with a `pipeline_run_id` and `iteration_number`. This let me discover that 60% of loops were caused by the same three source domains having inconsistent data. I added a pre-filter step: if a domain appears in my "unreliable_sources" table (maintained manually, 47 domains), the researcher skips it and searches again.

## One Honest Limitation

**The pipeline cannot handle "write this like [specific author]" requests reliably.**

I've tried few-shot examples, style embeddings, even fine-tuning a small model on the author's work. The writer agent either parrots surface-level tics (sentence length, favorite transitions) while missing the underlying reasoning patterns, or it drifts into parody by paragraph three. For voice-matching work, I still route to a human writer who knows the author. The pipeline handles "professional B2B SaaS tone" beautifully. It fails at "write like Paul Graham."

## Operational Details Worth Copying

**Observability:** Every agent call writes to `agent_runs` table: `run_id`, `agent_name`, `input_hash`, `output_hash`, `latency_ms`, `prompt_tokens`, `completion_tokens`, `model`, `temperature`, `error`. I have a Grafana dashboard showing p50/p95 latency per agent, error rate by type, cost per day. Alert fires if editor error rate > 15% over 1 hour.

**Version control:** System prompts live in Git, not the database. Each pipeline run records the `prompt_version` hash. When I change a prompt, I can compare output quality before/after with SQL.

**Idempotency:** The orchestrator generates a `content_hash` from the brief + style guide version. If the same hash arrives within 24 hours, it returns the cached result. Saves ~$15/day on duplicate requests.

**Kill switch:** Environment variable `PIPELINE_MODE=shadow` runs the full pipeline but returns the old single-prompt output to users. Lets me A/B test in production without risk.

## What I'd Build Next

A critic agent that runs *before* the researcher. Feed it the brief, have it predict "this will need 3+ loops because X." Route those to human immediately. The 8% review rate is mostly predictable failures—if I can catch them at the gate, the pipeline becomes truly hands-off for the other 92%.

---

*This pipeline has processed ~12,000 articles since I stabilized it. The code is messy, the prompts are long,
