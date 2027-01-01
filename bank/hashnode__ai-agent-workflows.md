# AI agent workflows

# Building AI Agent Workbreaks That Actually Finish

I used to think an AI agent was just a chatbot with a system prompt. Then I built one that was supposed to research a competitor, summarize their pricing page, and draft an outreach email. It researched, summarized, and drafted forever. It never sent the email. That loop cost me $47 in API credits before I killed the process.

The difference between a chatbot and an agent is not autonomy. It is structure. A chatbot waits for input. An agent follows a workflow: it plans, acts, observes, and decides whether to act again. Without hard boundaries, that loop becomes expensive and unpredictable.

Here is how I build agent workflows now, the specific stack I use, and the trade-off I accept every time.

## What an agent workflow actually is

An agent workflow is a loop with four parts:

1. **Planner**: The LLM decides which tool to call next based on the goal.
2. **Executor**: Code runs the tool and returns raw output.
3. **Memory**: Short-term state stores what has already been tried so the agent does not repeat itself.
4. **Router**: Logic decides whether the goal is met, the agent should try another tool, or the run should halt.

If any part is missing, the agent either stops too early or never stops at all.

## A concrete example: competitor research agent

I built a workflow that takes a company domain, finds their pricing page, extracts the three main tiers, and writes a one-paragraph sales email. The stack:

- **Language**: Python 3.11
- **Orchestration**: LangGraph (state graph)
- **Model**: GPT-4 via OpenAI API, temperature 0.2
- **Search**: Serper.dev API
- **Scraping**: BeautifulSoup with a 10-second page load timeout
- **Memory**: Redis, keyed by run ID, TTL of 24 hours
- **Delivery**: Draft only, saved to a local markdown file (no automatic send)

The state schema tracks four fields: `domain`, `search_results`, `pricing_text`, and `email_draft`. Each node in the graph updates one field and returns a command to the router.

## The workflow steps

**Step 1: Intent parsing**
The planner receives the domain and outputs a search query. Example output for `stripe.com`: `"Stripe pricing plans 2024"`. Wait, no years. Example output: `"Stripe pricing plans enterprise"`.

**Step 2: Search execution**
The executor calls Serper.dev. Cost is roughly $0.02 per search. It returns the top five URLs. The router checks if any URL contains the word "pricing". If not, the planner rewrites the query and tries again.

**Step 3: Scraping and extraction**
The agent fetches the best URL with BeautifulSoup. It strips navigation, footers, and cookie banners. It sends the cleaned HTML to the model with this instruction: "Extract the name, price, and included features for each pricing tier. Return JSON only."

**Step 4: Reflection**
Before writing the email, a separate model call reviews the JSON. If any tier is missing a price or feature list, the router sends the agent back to Step 2 with a refined query. I cap this at three reflection loops. Beyond that, the run halts and flags for manual review.

**Step 5: Draft generation**
The final node composes the email using the extracted JSON. It saves the draft to `/outputs/{run_id}.md` and logs total token usage to Redis.

## Numbers I track

For this specific workflow across fifty runs:

- Average completion time: 14 seconds
- Average cost per run: $0.18 (mostly model
