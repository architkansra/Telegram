# AI tools for passive income

# AI-Powered Passive Income

I have built a modest stream of passive income by combining a few AI‑driven tools with simple automation. Below is the exact workflow I use, the tools I rely on, and the numbers that show what’s possible.

## 1. Choose a niche that can be served automatically  

I focus on short, searchable “how‑to” articles that can be generated at scale. The niche is broad enough to avoid saturation but specific enough that a single AI model can cover most topics.

## 2. Generate content with a language model  

**Tool:** OpenAI’s ChatGPT API (gpt‑3.5‑turbo)  
**Setup:** I write a prompt template that includes the target keyword, desired word count (800‑1,200 words), and a list of sub‑headings.  
**Step‑by‑step:**  

1. Create a spreadsheet in Google Sheets with columns for keyword, primary sub‑heading, and secondary sub‑headings.  
2. Use a Zapier automation that reads a new row, sends the prompt to the API, and writes the response back to the sheet.  
3. The API call costs about $0.002 per 1,000 tokens; a typical article uses ~15,000 tokens, so the cost per piece is roughly $0.03.  

## 3. Publish the articles  

**Platform:** WordPress.com (free plan)  
**Process:**  

1. Export the article text from the sheet as a markdown file.  
2. Use the WordPress REST API (via a simple Python script) to create a new post, set the title, and publish it automatically.  

My blog now hosts over 200 posts, and the average monthly page‑view count is around 7,000. With an AdSense revenue rate of $4 per 1,000 page‑views, this translates to roughly $30 per month with virtually no additional effort.

## 4. Repurpose content for other revenue streams  

### 4.1. YouTube Shorts  

I feed the same prompts to a text‑to‑video tool (Pictory) that creates 60‑second videos from the article headings.  

- **Tool cost:** $0.01 per video (based on monthly subscription).  
- **Monetization:** After 1,000 views, I earn about $2 from the YouTube Shorts fund.  
- **Volume:** I produce 5 videos per week, which yields roughly $40 per month after the initial ramp‑up period.

### 4.2. Affiliate links  

Within each article I insert two affiliate links (Amazon and a niche‑specific program).  

- **Click‑through rate:** 0.5 % on average.  
- **Earnings:** With an average commission of $5 per sale, I make about $15 per month.  

## 5. Automation maintenance  

I run a GitHub Actions workflow that checks the Google Sheet daily for any API errors and sends me a Slack notification if a post fails to publish. The workflow costs $0 (free tier) and takes less than 5 minutes to set up.

## 6. Honest limitation  

The biggest trade‑off is the need for occasional manual review. While the language model produces coherent drafts, it can occasionally insert outdated facts or awkward phrasing. I spend roughly 2–3 hours each month verifying a handful of posts, which reduces the “truly passive” feel but keeps quality high enough to sustain traffic and revenue.

## 7. Summary of results  

- **Initial investment:** $0 (all tools have free tiers)  
- **Monthly earnings:** $85–$95 (AdSense + Shorts + affiliate)  
- **Time commitment:** ~3 hours per month for quality control  

By chaining a prompt‑driven content generator, a simple publishing script, and a few repurposing tools, I have created a self‑sustaining income stream that continues to run without daily involvement. The setup is replicable, the tools are widely available, and the only realistic constraint is the need for periodic oversight to maintain accuracy.
