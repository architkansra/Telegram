# Agent pipelines

# Agent Pipelines That Run Online Earnings on Autopilot

I use agent pipelines to handle the repetitive parts of my online-earning sites: finding keywords, checking competitor pages, drafting product roundups, and pushing them to affiliate links. A pipeline is just a chain of autonomous steps where one agent's output becomes the next agent's input. The output of the research agent feeds the writing agent, which feeds the publishing agent, which feeds the tracking agent.

Here is how I build and run them.

## The stack I use

I keep the toolbox small so I am not debugging ten different platforms at once.

- **Orchestration:** n8n self-hosted on a cheap VPS. It connects the nodes and handles retries when an API times out.
- **Search and scraping:** Serper.dev for search results, Apify for extracting page content when a site blocks simple requests.
- **Language models:** I route simple tasks to a cheaper model and complex reasoning to a more expensive one. I do not pay premium rates for keyword extraction.
- **State storage:** Google Sheets as the database. Each row is one project or one lead. Agents read and write to it directly.
- **Monetization:** Stripe for payments, plus affiliate network APIs where available.

## A pipeline I actually run

This is the exact flow for a niche review site that earns through affiliate commissions.

**Step 1: Opportunity detection.**  
A trigger runs every morning. It pulls a list of seed keywords from a Sheet, sends them to Serper.dev, and saves the top ten results for each keyword. Cost is roughly $0.001 per search.

**Step 2: Competitor analysis.**  
A second agent takes the saved URLs, scrapes the H1 tags, meta descriptions, and price mentions, and scores each page for thin content. If a page has fewer than 800 words and no comparison table, it gets flagged as an opening.

**Step 3: Content generation.**  
For flagged opportunities, a writing agent receives the competitor data and a product brief. It drafts a 1,200-word review with pros, cons, and a buy box. I use a temperature of 0.7 so the tone stays consistent but not robotic.

**Step 4: Human checkpoint.**  
The draft lands in a Google Doc. I spend ten minutes reading it, inserting my own affiliate links, and changing one example to a real product I have tested. I do not publish raw agent output without this step.

**Step 5: Publish and track.**  
Once I move the Doc status to "Ready," n8n pushes it to WordPress via the REST API. A final agent logs the post URL, target keyword, and expected commission in the Sheet.

## Numbers that matter

- Scraping 50 competitor pages costs about $2.00 through Apify.
- Drafting one article with a mid-tier model costs between $0.04 and $0.12 in tokens.
- The full pipeline runs in under twenty minutes per keyword batch.
- I check the Sheet every three days to see which pages are getting indexed and which affiliate links are earning.

## The honest limitation

Agent pipelines break when the target website changes its layout or when a search provider updates its rate limits. A scraper that worked last month can return empty selectors tomorrow. I spend roughly one afternoon per month fixing broken nodes and updating CSS selectors. If you hate maintenance, this system will frustrate you.

## How to start

Pick one repetitive task in your earning workflow. Build a two-agent pipeline: one agent gathers data, the second agent formats it. Run it manually first. Automate the schedule only after you have reviewed fifty outputs and trust the quality. Add more agents only when the first two are boringly reliable.
