# Agent pipelines

# Agent Pipelines: How I Chain LLMs So One Failure Doesn't Kill the Whole Job

I've been running agent pipelines for about eighteen months now, and the single biggest lesson I learned the hard way is this: a pipeline is not a chatbot with extra steps. It's a production line where every station can break, and if you don't design for breakage, you'll spend your evenings re-running jobs by hand.

Here's what actually works for me.

## What I Mean by "Pipeline"

When I say agent pipeline, I mean a sequence where the output of one LLM call becomes the input to the next, often with a tool call or a code step in between. My most reliable one looks like this:

1. **Fetch** — pull raw input (a product page, a SERP result, a CSV row)
2. **Extract** — an LLM call with a strict JSON schema outputs structured fields
3. **Transform** — a Python step cleans, validates, and routes the data
4. **Generate** — a second LLM call writes the final artifact (description, listing, email)
5. **Check** — a third LLM call (different model) scores the artifact against a rubric
6. **Gate** — if score < 4/5, loop back to Generate with the critique; if it fails 3 times, route to a human queue

That's six stages. The version I shipped first had three stages and no gate. It produced garbage roughly one in four runs and I couldn't tell which run was the garbage one. The gate alone cut my bad-output rate from ~25% to under 4%.

## The Tools I Actually Use

- **LangGraph** for orchestration. I tried CrewAI and AutoGen first. CrewAI was fine for demos; AutoGen's group chat model made debugging a nightmare because I couldn't tell which agent said what when. LangGraph's explicit edges and state object meant I could replay a failing run by feeding it the saved state.
- **Pydantic** for every boundary. Every stage's output is a typed model. If stage 2 returns a string where stage 3 expects a float, the pipeline fails loudly at stage 2 instead of producing a plausible-looking wrong number three steps later.
- **SQLite** for state persistence. Not Postgres, not Redis. A single file I can copy, inspect with a GUI, and delete when I'm testing. For my volume (a few thousand runs per week), SQLite is faster than the network round-trip to managed Postgres.
- **Instructor** for structured output. I stopped writing regex parsers on LLM output the day I discovered Instructor. Constrained decoding plus Pydantic validation means I get either a valid object or a clear error, never a half-parsed mess.

## The Three Rules That Made It Reliable

**Rule 1: Never let an LLM decide to call a tool without a schema.** Free-form tool use is how you get an agent that calls `delete_record` because it "thought it would help." Every tool has a typed argument model and a max-retries of 2 on validation failure. After that, it raises and the run halts.

**Rule 2: Separate the planner from the executor.** One agent figures out what to do; a different code path does it. When I let the same agent both plan and execute, it would occasionally "plan" by just doing the thing, skipping steps, and then report success. Splitting them fixed this. The planner outputs a JSON plan; the executor runs it deterministically.

**Rule 3: Idempotency keys on every external write.** Every API call that mutates state gets a key derived from `hash(run_id, stage, input_hash)`. If a stage retries, it doesn't double-create a listing or double-send an email. This single change eliminated the duplicate-listing problem I was having with a marketplace API.

## A Concrete Example: Product Listing Pipeline

The pipeline that earns the most for me is a product-listing generator. Input: a raw product title and a supplier URL. Output: a marketplace-ready listing with title, bullets, and description.

- Stage 1 fetches the supplier page with `httpx` and extracts the text with `trafilatura`. ~0.3s.
- Stage 2 (GPT-4o-mini, $0.0004/run) extracts brand, model, key specs into a Pydantic model. Validation fails ~6% of the time; retry with the error message appended usually fixes it.
- Stage 3 is pure Python: normalize units, drop banned words from a blocklist, check the spec count is between 3 and 12.
- Stage 4 (Claude Sonnet, $0.011/run) writes the listing in the marketplace's required format.
- Stage 5 (GPT-4o-mini again, $0.0006/run) scores it: keyword coverage, spec accuracy vs. stage 2 output, tone match. If < 4/5, feed the critique back to stage 4 with a max of 3 retries.
- Stage 6 writes to the marketplace API with the idempotency key.

Total cost per run: about $0.012. Total runtime: 8-14 seconds. At my volume, that's roughly $40/month in LLM costs for a pipeline that produces listings I'd otherwise pay $3-5 each for.

## The Honest Limitation

Here's the trade-off I don't talk about enough: **pipelines are rigid, and rigidity is expensive to change.** When my marketplace changed its listing format requirements last quarter, I had to update the Pydantic models, the stage 4 prompt, the stage 5 rubric, and re-test the whole flow. That took a weekend. A human writer would have just... adapted the next day. My pipeline is cheap per unit but the fixed cost of modification is real, and it's invisible until something changes.

The mitigation I use: keep every prompt and schema in version-controlled files, not in code. When the format changes, I diff the old and new prompt, update only what's needed, and run a golden-set of 50 historical inputs through the pipeline to check for regressions before shipping. That golden set lives in a folder of JSON files. It's unglamorous and it's the reason I trust the pipeline at all.

## One Thing I'd Do Differently

Start with the golden set before writing any pipeline code. I built the pipeline first, then realized I had no way to prove it worked. Building the test set first would have saved me three weeks of guessing.
