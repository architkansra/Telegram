# AI agent workflows

# AI Agent Workflows: A Practical Framework for Automation

I spent years debugging why my automations fell apart the moment a model hallucinated a parameter or a network request timed out. What kept them running wasn't fancier models, but a small set of repeatable patterns I now use across different projects.

## What an "agentic" workflow actually does

At the core, an agent workflow differs from a simple script by three things: memory of past steps, a decision point that chooses the next action, and a way to verify that the action succeeded before moving on. I organize every agent I build around these three pillars, regardless of whether I'm using OpenAI functions, a local LLM, or a hosted platform like LangChain or AutogPT.

The most common structure I rely on looks like this:

1. **Input parsing** – Extract the user's intent into a small, structured object (usually JSON). I keep a tight schema here; if the LLM can't conform, I fall back to a regex or a simple validator before anything else runs.

2. **Tool selection** – Based on the parsed intent, the agent picks one or more tools. I usually map intent categories to tool names in a dictionary. This keeps the prompt small and the routing deterministic.

3. **Execute & validate** – Run the tool, capture the output, and check it against a success predicate. If the predicate fails, the agent either retries (with a capped attempt count) or surfaces the error to the user.

I've found that keeping the "thinking" separate from the "acting" reduces bugs dramatically. The LLM decides *what* to do; a piece of deterministic code does the actual calling.

## Concrete steps I use to set up a working loop

If you're building from scratch, here's the exact sequence I follow, with specific tools and numbers that have stayed reliable for me:

- **Step 1: Define the schema.** I write a JSON schema that describes the expected input. I use `jsonschema` (Python) or `zod` (JavaScript) to validate before the LLM sees the request. This cuts down on "garbage in, garbage out" issues by roughly 70% in my experience.

- **Step 2: Build a tool belt.** I pick 3–5 tools that cover 80% of the use cases I need: a calculator, a search API, a file system handler, and a web request wrapper. I keep each tool's interface identical: `name`, `description`, `parameters` (following the function-calling format). This lets me swap models or platforms without rewriting the routing logic.

- **Step 3: Write the validation loop.** After each tool call, I check the output against a simple boolean function. Example: "did the web request return a 2xx status?" "does the file exist?" If false, I increment a counter. If the counter hits 3, I stop and report failure. This keeps the loop from spinning endlessly.

- **Step 4: Add a fallback prompt.** I keep a one-sentence system message that tells the agent what to do if it hits the retry limit. Something like: "The operation failed after 3 attempts. Summarize what was attempted and ask the user if they'd like to adjust their request."

I typically cap the total number of LLM calls per workflow at 7–9. Beyond that, the cost and latency climb faster than the value gained.

## One honest limitation

The biggest trade-off I've accepted is that these workflows are rigid by design. Because I rely on deterministic validation and a fixed tool set, the agent can't easily handle open-ended tasks that require creative iteration beyond the defined loop. If the user's intent drifts outside the schema, the agent either fails or asks for clarification. I've found this constraint actually
