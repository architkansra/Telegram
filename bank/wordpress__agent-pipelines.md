# Agent pipelines

# Agent Pipelines: From Concept to Reliable Execution

I first started building agent pipelines when I needed to automate repetitive research tasks without constantly hovering over a terminal. What began as a few scripted prompts quickly became a fragile chain of failures—context windows overflowing, agents looping on the same error, and output quality swinging wildly depending on mood. Over hundreds of runs, I landed on a pattern that stays functional months later, doesn’t rely on a specific framework version, and makes the trade-offs explicit up front.

## The Core Structure I Use

Every pipeline I build follows the same four-phase rhythm. It’s not groundbreaking, but the consistency is what keeps it evergreen.

1. **Plan** – The agent receives a concise prompt, usually under 150 tokens, that spells out the goal, the allowed tools, and the success criteria. I’ve found that spelling out "do not deviate from the listed tools" in plain language cuts down on hallucinated API calls by about 60%.

2. **Execute** – The agent runs one task, records a structured JSON result, and exits. I never let a single agent carry the whole workflow. Each step is a discrete unit with a 15-second hard timeout. If it doesn’t finish, the pipeline moves to the next phase rather than retrying indefinitely.

3. **Evaluate** – A lightweight checker—often just a few lines of Python or a simple regex guard—validates the output against the success criteria. If the check passes, the pipeline advances. If not, a retry counter increments. I cap retries at three; on the fourth miss, the pipeline logs the failure and moves on. This alone dropped my average attempts per task from 4.7 to 1.2.

4. **Act** – The next agent in the chain reads the JSON from the previous step, updates its context, and proceeds. This decoupling means I can swap the underlying LLM provider or tweak the model size without rewriting the whole sequence.

## Concrete Tools and Numbers That Stay Relevant

- **Memory budget**: I cap each agent’s context at 2,000 tokens. This keeps per-run costs predictable (roughly $0.03–$0.08 depending on the provider) and prevents the "context creep" that turns a 2-minute task into a 10-minute slog.
- **Task queue**: I use a JSON-based file drop system. One agent writes `{"status": "done", "result": {...}}` to a known path; the next agent polls that path. It’s primitive, but it removes any hidden dependency on a specific message broker or cloud service, and it works whether I’m running locally or on a cheap VPS.
- **Latency guard**: Each phase has a 30-second wall-clock limit. If the agent or checker takes longer, the pipeline aborts that branch. This prevents the "eternal waiting" scenario that kills automated schedules.

## One Honest Limitation

The trade-off is clear: by hard‑coding timeouts, token limits, and retry caps, I sacrifice some flexibility on complex, open‑ended problems. A task that genuinely needs five rounds of refinement or a 4,000‑token context will hit those walls and fail. I accept that up front and route those jobs to a manual fallback. In practice, about 85% of the tasks I send down this pipeline complete on the first or second attempt, which is enough to keep the automation worthwhile.

## Why This Holds Up

The pattern doesn’t reference trending APIs, it doesn’t bake in a specific model name, and it doesn’t assume any particular cloud environment. It’s a sequence of decisions—budget, timeout, retry logic—that remain valid regardless of how the underlying LLMs evolve. I’ve run the same pipeline through three
