# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Pattern

I started building agent workflows because I was tired of copying data between three tools manually. My first attempt was a single prompt that tried to research, summarize, and format everything in one shot. It failed roughly six out of ten times. The fix wasn't a larger model; it was splitting the work into a loop where the system decides its next step based on what the previous step actually returned.

An agent workflow differs from a standard chain in one key way: a chain follows a fixed path, while an agent chooses its path. It observes tool output, decides whether the task is complete, and corrects itself if it is not.

Here is the pattern I use, the tools I have run it with, and the numbers that come out of it.

## The four-node loop

Every agent workflow I maintain follows the same four nodes:

1. **Planner** — An LLM receives the goal and available tools, then emits a single next action.
2. **Executor** — A deterministic tool runs that action (API call, browser click, database query, code execution).
3. **Observer** — A second LLM or a hard-coded check compares the result against success criteria.
4. **Reflector** — If the criteria are not met, the reflector appends the error and context back to the planner. The loop repeats until success or until a step cap is hit.

I usually cap the loop at five iterations. Without a cap, a misconfigured tool can burn through tokens and time chasing its own tail.

## A concrete example: lead enrichment

I run a workflow that takes a company domain and returns a structured profile: industry, employee count, pricing page URL, and a one-paragraph summary.

- **Input:** `example.com`
- **Step 1:** Planner decides to query a business-data API and fetch the homepage.
- **Step 2:** Executor calls Clearbit for firmographics and Playwright to scrape the homepage HTML.
- **Step 3:** Observer checks whether a `/pricing` or `/plans` link exists in the scraped HTML.
- **Step 4:** If missing, the planner tries the sitemap XML. If still missing after two tries, the observer marks pricing as "not found" and the workflow ends.

Total runtime: about 90 seconds. Token cost: roughly $0.06 to $0.10 per lead, depending on page length. API fees for enrichment are separate.

## The stack I actually use

- **Orchestration:** LangGraph (Python). I prefer it over higher-level frameworks because the state graph is explicit, which makes debugging failed loops easier.
- **LLM:** GPT-4o or Claude 3.5 Sonnet via API. I route simple routing decisions to the cheaper model and reserve the larger model for synthesis and reflection.
- **Memory:** Redis for short-term thread state within a single run; Pinecone for long-term knowledge across runs.
- **Tools:** Serper for search, Playwright for browser automation, SMTP for outbound email, and a few internal REST endpoints.
- **Deployment:** A webhook on Railway or Fly.io that triggers the graph and returns the final state as JSON.

## How I build one, step by step

1. **Define the goal and success criteria in one sentence.** If you cannot write the criteria, the observer cannot judge completion.
2. **List the tools with strict input/output schemas.** Vague tool descriptions cause the planner to hallucinate parameters.
3. **Code the happy path first.** Run the planner, executor, and observer manually with print statements. Confirm the data flows correctly before adding the reflection loop.
4. **Add the loop and a step cap.** Test with a bad input on purpose—give it a domain that does not exist—and verify it stops after
