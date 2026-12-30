# AI tools for passive income

# How I Build Passive Income with AI Tools

I have created a small online property that generates revenue without daily hands‑on work. Below is the exact setup I use, the tools involved, and the numbers that show how it works.

## 1. Choose a niche and secure a domain  
I focus on “budget travel gear” because the market is evergreen and search volume stays steady. I register a .com domain through Namecheap and point it to a WordPress host on SiteGround. The annual domain and hosting cost is roughly $60.

## 2. Install WordPress and a lightweight theme  
I use the Astra theme (free) because it loads quickly, which helps with SEO. After installing WordPress, I add the following plugins:  
- **WP Auto‑Post** – schedules published posts automatically.  
- **Smush** – compresses images to keep page weight low.  
- **Google Site Kit** – connects the site to AdSense and analytics.

## 3. Generate content with the OpenAI API  
I use the OpenAI API (GPT‑4) to write 800‑word articles.  
- Prompt template: “Write a how‑to guide for [keyword] targeting beginners, include 2 sub‑headings and a conclusion.”  
- Tokens used per article: ~5,000 (≈ $0.10 at $0.02 per 1,000 tokens).  
- I run the API via a simple Python script that calls the `/v1/chat/completions` endpoint and saves the result as an HTML file.

## 4. Automate publishing with Zapier  
Zapier connects the OpenAI output folder to WordPress:  
- Trigger: new file added to a Dropbox folder.  
- Action: WP Auto‑Post creates a new draft, inserts the HTML, sets the status to “Scheduled”, and publishes after a 24‑hour delay.  
- This eliminates manual upload steps.

## 5. Monetize with Google AdSense  
I enable AdSense on the site and place three responsive ad units per article.  
- Average CPM (cost per mille impressions) for travel content is about $5.  
- With an estimated 10,000 pageviews per month, monthly earnings are roughly $50.  
- AdSense payments are automatic once the $100 threshold is reached.

## 6. Optional: Add AI‑generated images  
I use Stable Diffusion (local) to create featured images.  
- Cost: electricity and GPU time, roughly $0.05 per image.  
- Images are saved in the same Dropbox folder, triggering the Zapier workflow to insert them into the article.

## 7. Workflow summary  
1. Pick a keyword (e.g., “lightweight backpack”).  
2. Run the Python script → generate text and image files.  
3. Dropbox sync → Zapier creates a scheduled post.  
4. Site publishes → AdSense serves ads → revenue accrues.

## 8. Honest limitation / trade‑off  
The main trade‑off is content quality. AI‑generated articles are coherent but often lack deep expertise or unique anecdotes. I spend about 15 % of the total time reviewing and lightly editing each post to ensure accuracy and readability. This manual step reduces the “hands‑off” claim but is necessary to keep the site credible and avoid penalties from search engines.

## 9. Tools recap (prices are approximate)  
- Domain & hosting: $60 / year  
- OpenAI API: $0.10 per
