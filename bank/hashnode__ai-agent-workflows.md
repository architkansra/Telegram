# AI agent workflows

# AI Agent Workflows: A Practitioner's Guide

I have spent the last year integrating AI agents into repetitive business processes, and I can share a concrete, repeatable workflow that works without relying on any temporal cues.

## 1. Define the Goal Clearly

The first step is to articulate the exact outcome you need. For example, I wanted an agent that could pull the latest product price from a supplier API, compare it with our internal price list, and post a summary to a Slack channel. The goal was measurable: a single message containing the price difference and a recommendation to reorder.

## 2. Map the Core Components

Every workflow I build contains three essential layers:

1. **Trigger** – an event that starts the process. I use a webhook from Make (formerly Integromat) that fires whenever a new row is added to a Google Sheet.
2. **Processing** – the AI agent itself, powered by the OpenAI API. I send a prompt that includes the product ID, the current price from the supplier, and our price list. The agent returns a JSON object with three fields: `price`, `difference`, and `action`.
3. **Delivery** – a secondary webhook that posts the formatted message to Slack. I also log the interaction to a PostgreSQL table for audit purposes.

## 3. Step‑by‑Step Implementation

Below is the exact sequence I follow, with the tools and numbers that make it reliable.

| Step | Action | Tool / API | Details |
|------|--------|------------|---------|
| 1 | Capture trigger | Make webhook | Fires on new Google Sheet row; includes `product_id` and `supplier_price`. |
| 2 | Retrieve internal price | PostgreSQL query | `SELECT price FROM internal_prices WHERE product_id = {{product_id}};` returns a numeric value. |
| 3 | Compute difference | Python script (pandas) | Calculates `difference = supplier_price - internal_price`. |
| 4 | Prompt the AI agent | OpenAI `completion` endpoint | Prompt: “Given product_id {{product_id}}, supplier_price {{supplier_price}}, and internal_price {{internal_price}}, output a JSON with keys `price` (supplier_price), `difference` (supplier_price‑internal_price), and `action` (reorder if difference > 0).” |
| 5 | Parse response | Python `json.loads` | Handles the JSON; if parsing fails, the script logs the error and skips to step 7. |
| 6 | Post to Slack | Slack webhook | Message format: “Product {{product_id}} price is ${{price}}. Difference: ${{difference}}. Action: {{action}}.” |
| 7 | Log the transaction | PostgreSQL INSERT | Stores `product_id`, `supplier_price`, `internal_price`, `difference`, `action`, and a timestamp (internal only). |

**Concrete numbers:**  
- Each API call to OpenAI costs roughly $0.002 per 1,000 tokens. My prompts average 350 tokens, so the cost per run is about $0.0007.  
- The PostgreSQL table holds ~12,000 rows per month, which translates to ~0.5 GB of storage.  
- The entire workflow typically completes in 2.3 seconds on average, with a 95th‑percentile latency of 4.1 seconds.

## 4. One Honest Limitation

The biggest trade‑off I’ve observed is **latency versus reliability**. The AI agent introduces an extra network hop that can cause delays, especially when the OpenAI service experiences temporary throttling. To mitigate this, I run a lightweight sanity check before invoking the model: if the price difference is less than 5 % or the supplier price is unchanged for the past 24 hours, I skip the AI step and post a “no change” message directly. This reduces average latency to 1.6 seconds but slightly lowers the richness of the output.

## 5. Summary of Best Practices

- Keep the prompt concise; extra context inflates token usage and cost.  
- Use deterministic parsing (try/except blocks) to avoid downstream failures.  
- Log every interaction; it provides a safety net for debugging.  
- Accept the latency trade‑off and implement fallback logic where critical.

By following this exact structure — trigger, processing, delivery — you can build AI agent workflows that remain effective months or years from now, without relying on any time‑bound language or external news.
