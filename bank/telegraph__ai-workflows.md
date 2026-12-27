# AI workflows

# The AI Workflow That Runs My Automated Income

I run a small automated income system that brings in roughly $1,200 a month with about four hours of maintenance per week. It is not fully passive—nothing with API connections ever is—but it is stable enough that I can step away for a weekend without checking dashboards.

The core is a chain of AI workflows. Here is the exact stack I use, the steps I follow, and where it still breaks.

## Step 1: Source topics with a keyword scraper

I keep a Google Sheet with seed keywords in my niche. A Make.com scenario watches that sheet. When I add a row, it calls the Perplexity API to pull five questions people are asking about that keyword. I set the temperature to 0.3 so the answers stay factual. Output: about 25 article ideas per week.

## Step 2: Draft with a local LLM

I send those ideas to a self-hosted instance of Llama 3 running on a Hetzner server. I use a prompt template I refined over several months. It asks for a 1,200-word article with H2 headers, a short introduction, and one product recommendation section. I cap the length because longer drafts cost more in compute and take longer to edit. Each draft costs about $0.12 to generate.

## Step 3: Human edit and voice check

I never publish raw AI text. I spend roughly 20 minutes per article rewriting the first paragraph, adding one detail from my own experience, and verifying that the product recommendation matches something I have actually used. This is the part that cannot be automated without losing reader trust.

## Step 4: Publish and distribute

A Zapier workflow moves the finished draft from Notion to WordPress, assigns the category, and schedules it for 9
