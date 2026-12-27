# AI agents

# The 3-Step Agent Loop That Actually Stopped Hallucinating For Me

I spent four months burning through API credits on agents that confidently made things up. The fix wasn't a better model. It was structure.

Here's the loop I run now on every agent I build:

**1. Plan with a schema, not prose.** Before any tool call, I force the model to output a JSON plan with keys: `goal`, `steps[]`, `tools_needed[]`, `unknowns[]`. If `unknowns[]` is non-empty, the agent must call a search or ask before proceeding. This single change cut my fabrication rate by about 70%.

**2. Every tool result gets a confidence tag.** I prepend tool outputs with `[confidence: high|medium|low]` based on source (internal DB = high, web scrape = medium, LLM-generated = low). The model sees this and downweights shaky data in its next step. Sounds trivial. It works.

**3. A verifier pass with a different model.** After the agent produces a final answer, I run it through a cheaper model (I use Haiku) with a strict prompt: "List any claim not directly supported by the tool outputs above." If it flags more than two items, I reject and retry once. If it still fails, I return the partial result with flags attached rather than pretending.

Trade-off I'm honest about: this loop adds 3-6 seconds of latency per task and roughly doubles token cost. For a customer-facing bot that's painful. For anything where a wrong answer costs me a refund, a bad review, or my reputation, it's the cheapest insurance I've found.

Skip the loop on chat. Use it on action.
