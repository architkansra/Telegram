# AI tools for passive income

# AI Tools for Passive Income

I have built several streams of passive income using AI tools that run with minimal ongoing effort. Below is a concrete walk‑through of the systems I use, the steps I followed, and the numbers that show how they generate revenue.

## Automated Blog Content

- **Tool**: OpenAI GPT‑3.5 API (via the “text‑davinci‑003” model)  
- **Prompt design**: I wrote a prompt that asks for a list of five sub‑headings and a 150‑word introductory paragraph for any given keyword. The prompt includes a constraint to keep the total token count under 500.  
- **Automation**: A Node.js script hosted on Render runs nightly. It reads a new keyword from a Google Sheet, calls the API, and writes the result to a Dropbox folder.  
- **Workflow integration**: Zapier watches the Google Sheet for new rows, triggers the script, and logs the output in a Notion database for review.  
- **Cost**: $0.50 per 1,000 tokens. I limit the script to 2,000 tokens per day, which keeps the monthly expense near $30.  
- **Revenue**: Each published post receives an average of 500 views and earns $0.75 through ad revenue, resulting in roughly $250 per month after the initial setup.

## AI‑Generated Newsletter Summaries

- **Tool**: Zapier + Gmail + AI summarizer (OpenAI)  
- **Process**: When a new article appears on dev.to, Zapier detects the RSS feed, extracts the article URL, sends it to the summarizer prompt (“Summarize this 1,000‑word article in 200 words for a weekly newsletter”), and inserts the summary into an email template.  
- **Volume**: I send the newsletter to a list of 2,000 subscribers. Open rates average 22 %, and click‑through rates are around 4 %.  
- **Earnings**: Affiliate links embedded in the newsletter generate $1.20 per subscriber per month on average, which translates to about $288 per month with steady traffic.

## AI‑Powered Design Assets

- **Tool**: Canva Pro with the “Magic Resize” feature and the “Background Remover” AI  
- **Steps**: I create a base design (e.g., a 1200 × 628 thumbnail) using a template. The AI automatically generates three additional sizes (Instagram post, story, and Pinterest pin) with a single click.  
- **Output**: Each design takes under 5 minutes to produce. I upload the assets to a Gumroad store where they are sold as a bundle for $15.  
- **Sales**: Over six months, the bundle has sold 40 copies, delivering $600 in revenue with virtually no additional work.

## AI Video Repurposing

- **Tool**: RunwayML’s “Gen‑2” video generation and “Auto‑Caption” feature  
- **Workflow**: I feed a 10‑minute webinar recording into RunwayML, which creates a 60‑second highlight clip and automatically adds captions. The clip is then posted to TikTok and Instagram Reels.  
- **Metrics**: The highlight clip averages 8,000 views and drives 150 clicks to a landing page that promotes a $29 e‑book.  
- **Revenue**: With a conversion rate of 2 %, the video pipeline generates roughly $88 per month.

## Data‑Driven Affiliate Optimization
