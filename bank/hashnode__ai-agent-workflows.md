# AI agent workflows

# How I Build AI Agent Workflows That Run Without Supervision

The first agent workflow I built cost me $47 in API credits and produced a 12-page report about the wrong company. I had given it a search tool, a web scraper, and a single instruction: "Research this competitor and summarize their pricing." It searched, scraped a pricing page from a company with a similar name, and kept refining the wrong answer for six iterations because I never gave it a stop condition.

That taught me what an agent workflow actually is. It is not a chatbot. It is not a single prompt with a lot of context. An agent workflow is a loop where a model decides which tool to call, interprets the result, and decides whether to call another tool or finish. The model is the runtime; the tools are its hands; the workflow is the skeleton that keeps it from flailing.

Here is how I build them now, and where they break.

## The anatomy of a workflow I trust

I run unattended workflows for lead enrichment and content repurposing. The structure is always the same:

1. **Input validation** – A strict schema checks that the input exists and is not empty. If the input is missing, the workflow stops before any model call.
2. **Planner step** – The model receives the goal and returns a JSON list of steps, not prose. I set temperature to 0.1 here so it does not get creative.
3. **Tool execution layer** – Each step maps to one tool. I use Python for calculations, Serper.dev for web search, and the Anthropic or OpenAI API for summarization. The tool output goes back into the context as raw text, never as a summary written by the model.
4. **Router** – After each tool result, a small classifier (often just a few-shot prompt) decides: continue, retry with different parameters, or stop. I cap this at five loops.
5. **Formatter** – A final template converts the accumulated observations into the output format I actually need: a CSV row, a Slack message, or a draft email.

I log every tool call with its input, output, latency, and token count. Without that log, debugging an agent is like debugging a distributed system with no traces.

## A concrete example: competitor price monitoring

I built a workflow that monitors three competitor URLs for pricing changes. Here is the actual sequence:

- Step 1: Fetch HTML from the URL using a headless scraper tool.
- Step 2: Extract elements matching a CSS selector I hardcoded for that site (`.price-block`, `.plan-card`, etc.).
- Step 3: Send the extracted text to a model with the prompt: "Extract the monthly price and plan name. Return JSON only. If no price is found, return null."
- Step 4: Compare the result to the previous run stored in a SQLite database.
- Step 5: If the price changed, draft a Slack message and send it.

The whole thing runs on a schedule through n8n. Each execution takes about 90 seconds and costs roughly $0.03 in API credits. I have it running for ten URLs, so my monthly spend stays under $10.

## My tool stack

I do not chase new frameworks. I use:

- **Orchestration:** n8n or a simple Python script with `asyncio`
- **Models:** GPT-4o or Claude 3.5 Sonnet, accessed via API with temperature between 0.1 and 0.4 depending on the step
- **Search:** Serper.dev or Tavily
- **Scraping:** Playwright or BeautifulSoup, depending on whether the site is JavaScript-heavy
- **Storage:** SQLite for local runs, PostgreSQL for anything that runs more than once a
