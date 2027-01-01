# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

The first autonomous agent I deployed entered an infinite loop, called the same search tool forty times, and burned through twenty dollars in API credits before I noticed the terminal was still running. That failure taught me the difference between a clever demo and a workflow I can trust.

An AI agent workflow is not a single prompt. It is a structured loop where a model decides which tools to use, interprets the results, and decides what to do next. Over time I have settled on a repeatable pattern that keeps those loops bounded, observable, and cheap enough to run repeatedly.

## The four-node pattern I use

Every agent workflow I build follows the same skeleton. I name the nodes after their function, not after any specific library, because the logic matters more than the framework.

1. **Intent parser.** Converts raw user input into a strict JSON schema. I use Pydantic models to force fields like `objective`, `constraints`, and `expected_output_format`. If validation fails, the workflow stops immediately instead of guessing.
2. **Planner.** Breaks the objective into no more than five sub-tasks. I set temperature to 0.1 here so the plan stays deterministic. Each sub-task gets a name, a list of required tools, and a success criterion.
3. **Executor.** Runs one sub-task at a time. Each tool call has a thirty-second timeout and a maximum of three retries. If a tool fails three times, the executor flags the sub-task as blocked and moves to the next one rather than stalling the whole run.
4. **Verifier.** Checks the final output against a rubric before returning it to the user. I use a separate model call for this, usually at temperature 0.0, with instructions to reject vague answers, missing citations, or unsupported claims. If verification fails, the verifier sends a structured error note back to the planner, which revises the plan and runs again.

## A concrete example: research brief generation

I recently rebuilt an internal tool that produces short research briefs from a list of URLs. Here is how the workflow processes a single request:

- **Input:** Five URLs and a request to summarize pricing models.
- **Intent parser output:** `{"objective": "extract pricing tiers", "constraints": ["include currency", "note free tiers"], "expected_output_format": "markdown table"}`
- **Plan:** Visit each URL, locate the pricing section, extract tier names and monthly costs, normalize currency to USD, compile table.
- **Execution:** The browser tool fetches pages in parallel where possible. A parser extracts text. A normalization step converts "€29/mo" to USD using a fixed exchange rate stored in a config file, not an external API, so the cost does not fluctuate.
- **Verification:** The verifier checks that every URL has a corresponding row, every price includes a currency symbol, and no row contains the phrase "I could not find." Missing rows trigger a retry for that specific URL only.

A full run takes about ninety seconds and costs roughly four cents in tokens. The same request handled by a single long prompt without verification often hallucinates prices or skips URLs entirely.

## Memory and state

I give the agent a short-term memory buffer that holds the last ten tool results within a single run. For cross-run memory, I store successful plans and their outputs in a vector store with a similarity threshold of 0.85. When a new request arrives, the intent parser checks for similar past successes and reuses the plan structure if the match is strong enough. This reduces token usage by about thirty percent on repetitive tasks.

## Tools I actually reach for

- **Python** for orchestration and schema validation
- **Pydantic** for input and output contracts
- **A local vector store** (FA
