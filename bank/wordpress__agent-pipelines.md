# Agent pipelines

# How I Built a Three-Agent Pipeline for Automated Content Earnings

I stopped manually writing product comparison posts after I realized I was spending four hours on research for every one hour of actual writing. I built an agent pipeline that handles the research, drafting, and publishing stages without me touching the keyboard for each post.

An agent pipeline is a sequence of autonomous steps where each agent completes a specific task and hands its output to the next agent. I run three agents in sequence: a Researcher, a Writer, and a Publisher.

Here is the exact stack I use:
- n8n for workflow orchestration
- SerpAPI for search results
- OpenAI GPT-4 for language generation
- Google Sheets for the input queue and output log
- WordPress REST API for publishing

The pipeline starts when I add a row to a Google Sheet. The row contains a target keyword, a product category, and my affiliate ID. That row triggers the first agent.

Agent one is the Researcher. It takes the keyword, runs a SerpAPI search, scrapes the top five results, and extracts product specifications, pricing, and customer complaints. It outputs a structured research brief in JSON format. This step usually takes about 45 seconds and costs roughly $0.12 in API fees.

Agent two is the Writer. It receives the research brief and writes a 1,200-word comparison post. I gave it strict instructions: use H2 headings for each product, include a pros and cons table, insert my affiliate link in the first product mention, and end with a verdict section. The Writer produces a draft in about 90 seconds at a cost of roughly $0.45.

Agent three is the Publisher. It formats the draft into WordPress-compatible JSON, sets the post status to draft, assigns the category, and pushes it through the WordPress REST API. I review every draft before publishing, but the pipeline handles formatting, metadata, and affiliate link insertion automatically.

A full pipeline run costs about $0.80 in API fees and produces a publish-ready draft in under three minutes. I keep a running log in Google Sheets so I can see which keywords generate the most traffic and adjust the Writer’s instructions accordingly.

The honest limitation is that the Writer occasionally hallucinates product specifications or pricing that changed after the research agent scraped the page. I have to fact-check the draft before publishing, which means the pipeline is semi-automated rather than fully hands-off. If you need zero human oversight, this setup will not work without adding a fourth verification agent, which increases cost and complexity.
