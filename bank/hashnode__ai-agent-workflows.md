# AI agent workflows

# Designing Durable AI Agent Workflows

I first built agent workflows when the tooling was barely out of the experimental phase. What started as curiosity became a practical need: I wanted reliable output without constantly babysitting every response. Over hundreds of runs, a pattern emerged that I keep coming back to, not because it’s fashionable, but because it actually holds up under real‑world constraints.

### The Core Loop I Use

Every workflow I set up follows the same five-stage structure. I don’t force it into a rigid framework; instead, I shape each stage to fit the task at hand.

1. **Objective framing** – I write the goal as a single, concrete prompt. Vague instructions snowball into errors fast. I’ve found that spelling out the desired output format (JSON, markdown table, plain text) in the first message saves cycles later.

2. **Tool selection** – Rather than loading every available plugin, I match one skill to the task: a calculator for math, a search API for factual queries, a code interpreter for data transformation. Adding more tools than needed usually adds latency and failure points.

3. **Execution with limits** – I run the agent for a maximum of four to five loops. After that, the quality drop-off is consistent enough that I’d rather restart than chase diminishing returns. Each loop ends with a brief “reflection” step: the agent summarizes what it did and what’s left. This keeps the next iteration focused.

4. **Output aggregation** – The final step consolidates the reflections into the requested format. I use a simple post‑processing script that strips stray tags, validates the structure, and either returns the result or logs why it failed.

5. **Failure guardrail** – If the agent hits the loop cap three times in a row, I flag the run and return a human‑readable summary of what was attempted. This isn’t a fancy AI‑generated excuse; it’s a static check that prevents endless loops and makes debugging obvious.

### Concrete Numbers That Stay Relevant

- **Token budget:** I cap each agent turn at under 800 tokens. This keeps the cost per run to a few cents on most available models and prevents the context window from filling up with repetitive reflections.
- **Loop cap:** Maximum five iterations per run. Beyond that, the marginal gain in completeness rarely justifies the added cost or response time.
- **Failure threshold:** Three consecutive cap‑hits trigger a manual review flag. This ratio has held steady across different model versions and task types.

### One Honest Trade‑off

The workflow above is predictable, but it’s not magic. By capping loops and keeping token budgets tight, I sacrifice breadth for depth. Complex, multi‑stage tasks that genuinely need more than five decision points often require splitting into separate runs or accepting a higher error rate. I’ve learned to design the initial prompt so the agent can stop early if the objective is already met, rather than forcing it through all five stages every time.

### A Minimal Working Example

Here’s the exact prompt structure I use for a typical data‑extraction task:

```
Goal: Extract the product name, price, and availability from the given HTML snippet.
Output format: JSON with keys "name", "price", "availability".
Constraints: Keep the total token usage under 800. If the information isn’t present, set the value to null. Do not make up details.
Loop limit: Maximum 4 iterations. After each loop, summarize what was found and what’s still missing.
```

I drop this into any LLM interface that supports system‑user message pairs, and the agent runs the loop structure described earlier. The result is usually ready to copy‑paste into a spreadsheet or API payload without additional cleaning.

### Why This Still Works

The pattern isn’t tied to a specific model version, framework, or headline‑grabbing feature.
