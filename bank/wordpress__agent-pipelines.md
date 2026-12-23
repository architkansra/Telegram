# Agent pipelines

# Agent Pipelines: How I Chain AI Workers So Nothing Falls Through the Cracks

I spent two years running AI tasks one at a time — open a chat, paste a prompt, copy the result, paste it into the next tool. It worked, but it cost me about 90 minutes a day in tab-switching and context loss. The fix wasn't a bigger model. It was an agent pipeline: a fixed chain of specialized workers, each with one job, passing structured output to the next.

This is how I build them, with real numbers and the one trade-off I'd warn anyone about.

## What an agent pipeline actually is

An agent pipeline is a sequence of AI workers where the output of step N becomes the input of step N+1, and each worker has a narrow scope. The key word is *narrow*. A single mega-prompt that says "research, outline, draft, edit, and format" fails because the model's attention dilutes across tasks. A pipeline with five focused agents, each doing one thing well, produces more consistent output at lower cost.

My standard content pipeline has four agents:

1. **Scout** — given a topic, returns 5 angles, a target reader profile, and 3 source leads. ~400 tokens out.
2. **Architect** — takes the chosen angle and returns a section outline with word budgets. ~300 tokens out.
3. **Drafter** — writes section by section, never the whole piece at once. ~1,200 tokens per section.
4. **Auditor** — checks the draft against a checklist (claim support, banned phrases, reading level, internal link targets). Returns a pass/fail with line references.

Total token cost for a 1,500-word article: roughly 6,000–8,000 tokens. Running the same job as one prompt typically cost me 12,000+ tokens because I'd regenerate entire drafts after one bad paragraph.

## The handoff format is the real product

The pipeline only works if agents hand off *structured* data, not prose. I use JSON between steps with a fixed schema. Example Scout output:

```json
{
  "topic": "agent pipelines",
  "angle": "chaining narrow workers beats one big prompt",
  "reader": "solo operator automating content",
  "sources": ["internal playbook v3", "token cost log Q2", "audit checklist v4"]
}
```

The Architect reads only that JSON, never the raw topic. This matters because it prevents drift — the Architect can't accidentally re-interpret the angle. I learned this after three weeks of pipelines that quietly changed topic mid-run because every agent re-read the original brief.

## Tools I actually use

- **Orchestration**: a simple Python script with `asyncio` and the OpenAI-compatible client pointed at whichever model I'm testing. No framework. LangGraph and CrewAI are fine, but for four agents the overhead isn't worth it, and debugging a framework's state machine at 11pm is miserable.
- **State store**: a SQLite file per run. Each agent writes its JSON output to a row keyed by run_id and step name. If step 3 fails, I replay from step 2 without re-paying for step 1.
- **Retry logic**: 2 retries per agent with exponential backoff starting at 2 seconds. After that, the run pauses and writes to a `failed_runs` table for manual review. I never auto-skip a failed step — that's how garbage ships.
- **Cost guard**: a hard cap of $0.40 per run. If cumulative token cost exceeds it, the pipeline halts. This saved me from a $22 runaway loop once when a retry condition was wrong.

## The step that most people skip

Validation between agents. I put a small validator (just a JSON schema check plus two business rules) between every handoff. Rule one: the Drafter's section headers must match the Architect's outline. Rule two: the Auditor's "pass" requires zero unresolved flagged lines. These validators cost about 50 tokens each and catch roughly 1 in 7 runs. Skipping them cost me a published article with a fabricated statistic that took three days to find and fix.

## Numbers from 60 days of running this

- Median run time: 4 minutes 12 seconds, down from ~11 minutes of manual tab-hopping.
- Failure rate requiring human intervention: 8.3% (mostly Auditor rejecting Drafter output, which is the system working as designed).
- Cost per published article: $0.27–$0.38.
- Articles I had to fully rewrite by hand: 2 out of 60. Both were topics where I'd given a vague angle. Garbage in, pipeline out.

## The honest limitation

Pipelines amplify bad inputs. A single-prompt workflow fails gracefully — you read the output, sigh, and rewrite. A pipeline fails *confidently*: four agents will each produce polished work in service of a bad premise, and the Auditor only checks against the checklist, not against whether the premise was worth writing about. I now spend more time on the Scout step's angle selection than I ever did, because that's the one human judgment point that can't be delegated. Automate the labor, not the decision.

## If you're starting tomorrow

Build one pipeline for one repeatable task. Don't abstract it into a framework on day one. Write the Python. Log every run to SQLite. Add the cost cap before anything else. After 20 runs, look at which agent fails most and tighten its prompt — that's where the real gains are, not in adding a fifth agent.
