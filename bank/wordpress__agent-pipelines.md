# Agent pipelines

# How I Built a Multi-Agent Pipeline That Writes Publishable Articles for Under a Dollar Each

I spent three months running a single monolithic prompt that asked one LLM to research, outline, draft, and SEO-optimize an article in one shot. The output was mediocre, the cost was unpredictable, and I could not tell which step was failing. I split the work into a four-stage agent pipeline, and the quality jump was larger than any model upgrade I had tried.

This is the architecture I landed on, the numbers behind it, and the one trade-off I still wrestle with.

## The Four Stages

Each stage is a separate agent with one job, one model, and one strict output schema. No agent sees the internals of another stage beyond the structured handoff.

**Stage 1 — Researcher.** Takes a topic keyword and produces a JSON object: `{"title_angle": "...", "outline": [...], "sources": [...], "target_word_count": 1200}`. I run this on a mid-tier model because it only needs to organize facts, not prose. Budget: roughly 800 input tokens, 400 output tokens. Cost per run: about $0.004.

**Stage 2 — Drafter.** Takes the research JSON and writes the full article in markdown. Temperature set to 0.7. System prompt enforces a human practitioner voice: first-person, specific numbers, one limitation mentioned. This is the most expensive stage. Budget: roughly 1,200 input tokens, 1,800 output tokens. Cost: about $0.018.

**Stage 3 — Editor.** A cheaper model reviews the draft against a checklist: no date references, no filler openings, no claims without specifics, no emoji spam. It returns either `{"status": "pass", "changes": [...]}` or `{"status": "revise", "issues": [...]}`. If revise, the draft loops back to Stage 2 with the issue list appended. Loop cap: 2 iterations. Cost: about $0.003 per pass.

**Stage 4 — SEO packager.** Generates meta title (under 60 chars), meta description (under 155 chars), slug, and 3 internal link suggestions pointing at existing posts by tag. Cost: about $0.002.

Total per published article: roughly $0.027 in API calls. At one article per day, that is about $10 per month. The monolithic version cost more than double because I kept regenerating entire articles to fix one bad paragraph.

## Orchestration and State

I use a simple state machine, not a heavyweight framework. Each stage is a function that takes a `pipeline_state` dict and returns an updated dict. State is persisted to a SQLite row after every stage so a crash at Stage 3 does not lose Stages 1 and 2.

```python
def run_pipeline(topic):
    state = {"topic": topic, "stage": "research"}
    state = researcher(state)
    save(state)
    state = drafter(state)
    save(state)
    for i in range(2):
        state = editor(state)
        save(state)
        if state["editor_status"] == "pass":
            break
    state = packager(state)
    save(state)
    return state
```

No LangChain, no CrewAI. Those are fine, but a 40-line state machine is easier to debug when a stage silently drops a field. I spent two weeks debugging a framework issue that turned out to be a key-name mismatch between agents; the plain dict approach made it visible in five minutes.

## Failure Handling

Two failure modes matter most.

**Schema drift.** Early on, the Researcher would sometimes return markdown prose instead of JSON. I added a JSON schema validator between stages. If validation fails, the stage retries once with a stricter system prompt that includes the schema verbatim. If it fails twice, the pipeline halts and logs the raw output to a dead-letter file. Halt rate: about 1 in 40 runs.

**Editor loop exhaustion.** If the Editor rejects twice, I do not auto-publish. The draft goes to a human review queue. Roughly 8% of articles land here, usually because the topic requires a claim I cannot verify from the Researcher's sources.

## The Trade-Off I Still Accept

The pipeline is only as good as the Researcher's sources. I feed it a scrape of the top five search results plus two internal reference docs. If those sources are thin, every downstream stage compounds the thinness into confident-sounding emptiness. I have not solved this. The fix I am testing is a fifth "fact-checker" agent that cross-references each factual claim against the source set and flags anything unsupported. It adds $0.005 per article and catches maybe two bad claims per month. Whether that is worth it, I genuinely do not know yet. I am running it on half my topics to find out.

## What I Measure

Three metrics per pipeline run, logged to a CSV:

- `cost_usd` — sum of stage costs
- `editor_loops` — 0, 1, or 2
- `published` — boolean, false if halted or sent to review

Weekly I look at the ratio of published to attempted. It sits around 87%. The 13% that fail usually fail for reasons a better model would not fix: bad topic, thin sources, or a claim that needs a human to verify.

If you are building something similar, start with the state machine and schema validation before you add agents. The boring plumbing is what makes the pipeline trustworthy enough to leave running overnight.
