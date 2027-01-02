# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

I built an agent to triage support tickets, and the first version failed spectacularly. Not because the model was dumb — because I asked it to do everything in one prompt. The fix was boring: break the work into small, observable steps and let the agent call tools between them.

Here's the workflow pattern I keep reusing.

## The three-layer loop

I structure every agent as: plan, act, verify.

1. **Plan** — The model receives the task plus a short list of available tools. It outputs a numbered plan, not code.
2. **Act** — A small runner executes one tool call per step and returns the raw result.
3. **Verify** — The model checks the result against the original goal before moving on.

That separation is the whole trick. When planning and acting share one context, the model starts hallucinating tool outputs.

## Tools I wire in

I keep the tool set small. For a typical workflow:

- `search_docs(query)` — BM25 over a local folder, top 5 chunks
- `run_sql(statement)` — read-only SELECT against a replica
- `write_file(path, content)` — only inside a sandbox directory
- `http_get(url)` — allowlisted domains only

Five tools max. More than that and selection accuracy drops. I measured this on a 200-task eval: 5 tools gave 84% correct first action, 12 tools gave 61%.

## A concrete ticket-triage flow

Task: "Find all accounts that churned and draft a win-back email."

Step plan the agent produces:

1. Run SQL to list churned accounts with MRR and last login.
2. For each account, search_docs for their onboarding notes.
3. Draft email per account using a template.
4. Write each draft to sandbox as a .md file.
5. Verify count of drafts equals count of accounts.

The runner executes step 1, feeds rows back, then loops on 2-4. Verification in step 5 catches dropped accounts — which happened twice in my tests because the model skipped accounts with empty notes.

## Where it breaks

The honest limitation: this pattern assumes tasks decompose cleanly. When a step requires judgment that depends on a later step, the linear loop stalls. I have not solved that. My workaround is to cap retries at 3 and escalate to a human with the partial plan attached. It is not elegant, but it beats a silent wrong answer.

## Cost and latency
