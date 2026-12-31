# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner's Guide

When I first built my AI agent workflow for content aggregation, I needed a system that could run consistently without constant human oversight. The key wasn't the AI model itself, but how I structured the entire process from input to output.

My workflow handles 500 daily requests using a precise sequence of tools. First, I set up a Google Sheet as the input source where my script automatically adds new URLs to a dedicated row. This eliminates manual entry and ensures a clean dataset for each run. Next, I use n8n's HTTP Request tool to fetch content from each URL, limiting to 500 requests per execution to stay within API rate limits. Each request includes a retry mechanism with exponential backoff that handles temporary failures—this reduced failed fetches from 15% to under 3% in testing.

After fetching, I run a local LLM via Ollama on my M2 Mac Mini to summarize key points. I've configured it to output exactly 150 words per summary, which controls verbosity and stays within token limits. For example, processing a 5,000-word article takes 2.3 seconds with this setup. Finally, I push results to a Notion database using a restricted API token that grants read-write access only to the target database, preventing accidental data changes.

One trade-off I've accepted is the need for manual intervention when summarization fails. In about 5% of cases, the LLM produces nonsensical output requiring review. I've tried adding validation steps, but the time cost of troubleshooting remains higher than accepting minor manual oversight. This workflow has maintained 95% accuracy over six months of continuous operation without requiring model retraining.
