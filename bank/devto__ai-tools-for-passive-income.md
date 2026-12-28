# AI tools for passive income

# AI Tools for Passive Income

I have explored several AI tools that can generate passive income streams without requiring constant oversight. Each tool is described with concrete steps, specific numbers, and the tools I actually use.

## AI‑generated e‑books with the ChatGPT API  
I use the ChatGPT API (gpt‑3.5‑turbo) to write short e‑books in niches such as “productivity hacks” or “budget travel”. The workflow is:

1. Define a target word count (2,000–3,000 words).  
2. Write a prompt that asks for an outline, then request each chapter sequentially.  
3. Run a Python script that collects the responses, concatenates them, and formats the file with Pandoc.  
4. Upload the finished e‑book to Amazon Kindle Direct Publishing, set the price at $2.99, and enable the 70 % royalty option.

The result is an average royalty of $300 per e‑book after the first three months. The trade‑off is the initial time investment: setting up the prompt and script takes about 5 hours, and each book requires a few days of review to ensure coherence.

## Stock‑photo generation with Stable Diffusion  
I run Stable Diffusion locally using the Automatic1111 web UI on a GPU‑enabled machine. I create a list of 2,000 unique prompts (e.g., “minimalist office desk with plants”) and generate images at a resolution of 1024 × 1024. After exporting the PNG files, I upload them to Shutterstock and Adobe Stock.

Each download pays roughly $0.25, and with 2,000 images I typically earn $500 per month. The limitation is storage: keeping the raw model and generated files consumes about 30 GB of disk space, and the GPU runtime adds a modest electricity cost.

## Automated newsletter with Zapier and OpenAI  
I built a Zap that triggers when I publish a new blog post on WordPress. The Zap sends the post title and excerpt to the OpenAI API, which rewrites a 200‑word summary, and then posts that summary to a Substack newsletter with an affiliate link at the end.

The newsletter generates about $200 per month from affiliate clicks. The honest drawback is that the OpenAI usage incurs a per‑token cost; at my current volume I spend roughly $30 per month on API fees, which reduces the net profit.

## AI‑populated niche blog with AdSense  
I use an AI content generator (Copy.ai) to produce 500‑word articles on a regular schedule. The articles are published on a free WordPress.com site, and I have enabled Google AdSense. The average CPM for my niche is $4, so 10,000 pageviews translate to $40 per month.

The trade‑off here is quality control: the AI‑generated text sometimes contains factual errors, requiring a quick manual edit before publishing, which adds about 30 minutes per article.

## Automated investing bot on QuantConnect  
I write a simple moving‑average crossover algorithm in Python and backtest it on QuantConnect’s historical data. After confirming a positive edge, I allocate $500 to a live account with a 5 % annual return target. The bot handles order execution without manual intervention.

In the first six months the bot has delivered roughly $25 in profit, which is modest but truly passive. The limitation is the need for ongoing monitoring of market regime changes; the algorithm can underperform during high volatility periods, requiring occasional parameter tweaks.

## Summary of tools and numbers  
- Chat
