# AI tools for passive income

# AI Tools for Passive Income

I have built a modest passive‑income stack that relies on a handful of AI services, each chosen for its cost‑effectiveness and ease of automation. Below is a step‑by‑step outline of the tools I use, the concrete numbers that keep the system running, and the single trade‑off I accept to maintain it.

## 1. Content Generation with OpenAI GPT‑3.5

- **Tool**: OpenAI API (gpt‑3.5‑turbo)
- **Purpose**: Draft blog posts, product reviews, and niche‑topic articles.
- **Implementation**: I call the API from a small Python script hosted on a free tier of Google Cloud Functions. The script pulls a list of target keywords from a Google Sheet, formats a prompt, and stores the response in a Notion database.
- **Numbers**: Each 1,000‑token request costs $0.02. On average I generate three 800‑word articles per week, which translates to roughly $0.06 in API fees per week.

## 2. Image Creation with Stable Diffusion

- **Tool**: Stable Diffusion 2.1 running on a $5‑per‑month GPU instance (AWS EC2 t3.micro).
- **Purpose**: Produce featured images for each article.
- **Implementation**: The same Python script triggers a Docker container that runs the diffusion model, selects a random seed, and saves the output to an S3 bucket. A Cloudflare Worker then fetches the image URL and embeds it in the article markdown.
- **Numbers**: The GPU instance consumes about 0.5 kWh per day, costing roughly $0.07 monthly. Each image generation takes under two minutes, allowing me to produce 30 images per month without manual intervention.

## 3. Publication Automation

- **Tool**: Zapier (Free plan)
- **Purpose**: Move content from Notion to WordPress, Medium, and Substack.
- **Implementation**: A Zap is set to trigger when a new page is created in the Notion database. It formats the markdown, adds the image URL, and publishes the post to the connected platforms via their respective APIs.
- **Numbers**: Zapier runs 100 tasks per month on its free tier, which covers the volume of posts I generate.

## 4. SEO Monitoring with Ahrefs (Lite)

- **Tool**: Ahrefs Lite account
- **Purpose**: Track keyword rankings and organic traffic trends.
- **Implementation**: I schedule a weekly Ahrefs query that pulls the top 10 positions for the target keywords used in each article. The results are appended to a Google Sheet.
- **Numbers**: The Lite plan costs $95 per month; the expense is justified by the steady increase in organic traffic, which now accounts for roughly 35 % of total article views.

## 5. Monetization Channels

- **Affiliate Links**: Each article contains two carefully placed affiliate links. Click‑through rates average 1.2 %, generating a steady commission that covers the API and compute costs.
- **Ad Revenue**: Display ads on the WordPress sites earn roughly $0.15 per 1,000 page views. With an average of 5,000 monthly page views per site, the ad revenue adds about $0.75 per site per month.

## 6. The Honest Limitation

The primary trade‑off is the upfront computational expense versus the time required to design effective prompts. While the API and GPU costs are modest, crafting prompts that produce high‑quality, SEO‑friendly content can take several hours per week. This initial investment delays the point at which the system begins to generate meaningful revenue, but once the prompt library is solidified, the workload drops to near‑zero maintenance.

## 7. Summary of the Workflow

1. **Keyword research** – pull terms from a Google Sheet.
2. **Prompt generation** – script formats a concise prompt for GPT‑3.5.
3. **Article drafting** – API returns the text; I review for factual accuracy (a quick manual check takes less than five minutes per article).
4. **Image creation** – Stable Diffusion generates a unique illustration; the Cloudflare Worker stores the URL.
5. **Publication** – Zapier moves the markdown to WordPress, Medium, and Substack.
6. **SEO check
