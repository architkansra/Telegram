# AI agents

# The AI Agent That Finally Saved Me Time (And The One That Didn't)

I've tested six agent frameworks this year. Only two stuck.

**What worked: Claude + Browserbase for research compilation.**

Give it a topic — "every pricing page for B2B email tools" — and it opens 40 tabs, extracts tables, normalizes currency, outputs a CSV. Took 12 minutes. Would've taken me 3 hours. Cost: $2.30 in API credits.

The key was constraining the browser actions. My first prompt let it "explore freely." It went down a Reddit rabbit hole for 20 minutes. Second attempt: "Visit these 15 specific URLs, extract only the pricing table, ignore everything else." Clean run.

**What failed: AutoGPT-style autonomous loops for code tasks.**

Tried three variants. All hit the same wall: they write plausible-looking code that doesn't run, then spend 40 minutes debugging their own hallucinations. One agent rewrote my entire auth module to fix a typo in a comment. $18 in credits, zero merged PRs.

**The pattern I've settled on:**

1. **Narrow, verifiable tasks** — "extract X from Y" not "research Z"
2. **Human checkpoints** — agent produces artifact, I approve, agent continues
3. **Throwaway environments** — every run in a fresh container, zero state persistence

**Honest limitation:** I still can't trust an agent with write access to production. The one time I skipped review, it "optimized" a query by removing a WHERE clause. Took 4 hours to trace the data corruption.

Agents are power tools, not autopilots. Treat them accordingly.
