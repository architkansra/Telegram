# Agent pipelines

# How I Build Agent Pipelines for Automated Online Earnings

I stopped writing every piece of content myself once I built my first agent pipeline. An agent pipeline is a sequence of autonomous steps where each agent handles a specific job, passes its output to the next agent, and only hands off to a human when something breaks. I run these pipelines to generate niche content, place affiliate links, and send performance reports without touching each piece individually.

## The stack I use

I orchestrate everything in n8n because it lets me visualize the flow and retry failed steps without writing new code. For the language model layer, I call a large language model API directly from Python nodes inside n8n. I store vector context in Pinecone so agents can reference past high-performing pages. When a pipeline produces a publishable draft, I push it to WordPress via the REST API. For monetization, I inject affiliate IDs and send conversion data to a Google Sheet that feeds my dashboard.

## The pipeline I run most often

Here is the exact sequence I use for a content-and-monetization pipeline:

1. **Topic intake.** A trigger watches a Google Sheet row for a new keyword and target URL. The row includes the keyword, the product to promote, and a commission target.
2. **Research agent.** The first agent searches my vector database for the three best-performing pages on that topic, extracts their headings and word counts, and writes a brief.
3. **Drafting agent.** A second agent receives the brief and writes a 1,200-word article in Markdown. I prompt it to include one product mention every 400 words and to avoid generic introductions.
4. **Validation agent.** A third agent checks the draft for broken affiliate link placeholders, missing meta descriptions, and readability below grade 9. If it fails, the row moves to a "needs review" tab in the sheet.
5. **Publisher.** If validation passes, n8n posts the draft to WordPress as pending review. I get a Slack notification and publish manually.
6. **Tracker.** After seven days, a separate pipeline pulls traffic and click data from Google Analytics and appends it to the same sheet row.

## Numbers I track

Across fifty runs, my average cost per published article is $0.14 in API calls. The drafting agent takes about ninety seconds per article. The validation agent catches roughly 62 percent of formatting errors before they reach WordPress. I still review every final draft because I have not found an agent that consistently matches my voice on the first pass.

## The honest limitation

The trade-off is latency and cost stacking. Every agent I add increases the total time and API spend non-linearly. I once added a fourth "polishing" agent to rewrite introductions, and the pipeline jumped from three minutes to eleven minutes per article while only improving the human edit rate by 4 percent. I removed it. I keep pipelines lean and accept that the first draft will need a human pass before it goes live.

If you are building your own, start with two agents maximum—one to create, one to check—and add more only when the cost of a manual mistake exceeds the cost of running another agent.
