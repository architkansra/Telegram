# AI tools for passive income

# Leveraging AI Tools for Passive Income

I’ve built several streams of passive income using AI tools, and I’ll walk you through the exact workflow, the tools I use, the numbers I track, and the trade‑off I’ve learned to live with.

## Choosing a Niche and Content Model

1. **Identify a high‑demand, low‑competition niche** – I focused on “automation scripts for small business owners.”  
2. **Select a content format** – I create short, searchable blog posts that rank on Google and also serve as lead magnets for a newsletter.  
3. **Set up a publishing platform** – I use Hugo (static site generator) hosted on Netlify; the site updates automatically via a CI pipeline.

## Automating Content Creation

### 1. Prompt Engineering
- I keep a prompt template that asks the model to produce a 600‑word article with a specific structure (intro, three tips, conclusion, call‑to‑action).  
- Example prompt snippet:  
  ```
  Write a 600-word blog post about [topic]. Include an attention‑grabbing title, three bullet‑point tips, and a concluding paragraph that encourages readers to sign up for a free newsletter. Use a conversational tone.
  ```

### 2. API Integration
- I use the OpenAI API (GPT‑4) with a cost of $0.02 per 1,000 tokens.  
- Each article averages 800 tokens, so the cost per post is roughly $0.016.  
- I run a Python script that:
  1. Reads a CSV of target topics (≈200 rows).  
  2. Calls the API for each topic, stores the response in a markdown file.  
  3. Triggers a Netlify build via webhook.

### 3. Scheduling
- The script is scheduled with a cron job that runs nightly at 02:00 UTC.  
- Netlify automatically deploys the new markdown files, so the site is refreshed without manual intervention.

## Monetization Paths

| Stream | Mechanism | Typical Revenue per Month | Notes |
|--------|-----------|---------------------------|-------|
| Affiliate Links | Insert product recommendations in each post | $300 | Conversion rate ≈2% |
| Ad Revenue | Display ads via Netlify‑Edge | $150 | CPM ≈ $5 |
| Newsletter Sponsorships | Promote partner offers to 2,000 subscribers | $200 | Open rate ≈30% |
| Digital Product | Sell a “script bundle” for $49 | $400 | 8 sales per month |

Total estimated passive monthly income: **≈$1,050** after accounting for API costs (~$5) and hosting (~$10).

## Concrete Steps to Replicate

1. **Create a GitHub repo** for the Hugo site and add a `content/` folder.  
2. **Generate an API key** from OpenAI and store it in a `.env` file.  
3. **Write the prompt template** in a separate file (`prompt.txt`).  
4. **Build the Python script** (`generate_posts.py`) using `openai` and `pandas`.  
5. **Add a Netlify webhook** URL to the script and configure the site to trigger on push.  
6. **Set up a cron job** on a cheap VPS (e.g., $5/month) to run the script nightly.  
7. **Monitor performance** via Google Search Console and adjust topics
