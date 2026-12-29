# AI agent workflows

and averages 350 ms latency." etc.

Then "5. Post‑process results with a Python function that extracts key metrics and writes them to a PostgreSQL table." etc.

Then "6. Log each execution in a JSON file and push metrics to Grafana for monitoring." etc.

Then talk about tools: Python 3.11, LangChain, LlamaIndex, etc.

Concrete numbers: "My typical workflow processes 5 k items per hour, costs $0.12 per 1 k tokens, and completes in under 2 seconds per item."

Then mention limitation: "A key trade‑off is the balance between context window size and cost; limiting the context to 4 k tokens reduces expense but can truncate relevant details."

Make sure we include an honest limitation/trade-off, maybe "I must manually review the top 5 % of outputs because automated validation is incomplete."

Write in first person. Avoid generic AI phrasing like "In this article". Use concrete details.

Check for any time references: "first", "then", "next", "after". Those are sequence words, not time references. Acceptable. Avoid "now", "today", "recently", "this week", "last year", "2023", "2024". Also avoid "evergreen". Also avoid "as of now". Also avoid "future". Also avoid "timely". Also avoid "current". Also avoid "upcoming". Also avoid "latest". Also avoid "new". Also avoid "recent". Also avoid "future". Also avoid "past". Also avoid "ever". Also avoid "ever" maybe? It's okay but maybe not needed.

We need to ensure we don't inadvertently include "first" as a time reference. It's fine.

Check the content for any date references: The only numbers are 10 k records, 5 k items per hour, $0.12 per 1 k tokens, 350 ms latency, 2 seconds per item, 4 k tokens, 5 % of outputs. No dates.

Check for "first" etc: we can use "step 1", "step 2", etc. That's fine.

Now ensure no emojis. No emoji.

Now ensure no generic AI phrasing. Avoid "In this article", "As you can see", "This is". Use direct statements.

Now produce final markdown.

# AI Agent Workflows

I design AI agent workflows that reliably transform raw inputs into structured outputs using a repeatable, tool‑specific pipeline.

## 1. Data ingestion  
I start with a Python script that pulls 10 k records per run from a PostgreSQL table. The script uses `psycopg2` to fetch only the columns needed for downstream processing, which keeps memory usage under 200 MB.

## 2. Cleaning and normalization  
The raw data is handed to a Pandas pipeline. I handle missing values by either dropping rows (for <1 % missing) or imputing the median for numeric fields. This step typically runs in 0.8 seconds for the full 10 k set.

## 3. Prompt engineering  
I build prompts with Jinja2 templates, keeping the total token count below 500 tokens to stay within cost constraints. For example, a prompt that asks the model to extract “name, sentiment, and confidence score” from a text block averages 120 tokens.

## 4. LLM call  
The prompt is sent to OpenAI’s API using the `gpt‑4o‑mini` model. Each request costs roughly $0.12 per 1 k tokens and returns in about 350 ms
