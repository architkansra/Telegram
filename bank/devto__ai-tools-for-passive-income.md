# AI tools for passive income

# AI Tools for Passive Income

I have explored several AI‑driven systems that can generate revenue without constant active effort. Below is a step‑by‑step outline of the tools I use and the numbers I see.

## 1. Choose a niche and set up a site
I selected a niche around sustainable home gardening. I installed WordPress on a low‑cost shared host, added the Astra theme, and enabled the LiteSpeed Cache plugin. The total initial cost was under $100.

## 2. Generate content with AI
- **OpenAI API**: I prompt the model with “Write a 1500‑word article about companion planting for tomatoes.” The API returns a draft in seconds. I run the output through a plagiarism checker and add two personal anecdotes, which takes about 30 minutes per article.
- **Stable Diffusion**: For each article I generate a featured image using the prompt “tomato garden in a sunny backyard, realistic style.” The image costs roughly $0.02 per generation.

## 3. Automate publishing
I built a Zapier workflow that:
1. Triggers when a new article file is saved in a Dropbox folder.
2. Calls the OpenAI API to create a short excerpt.
3. Posts the article to WordPress using the REST API.
4. Sends the excerpt to a Ghost newsletter via Make (Integromat).

The workflow runs automatically; I spend less than 5 minutes per week monitoring it.

## 4. Monetize the traffic
- **Ad revenue**: After three months the site receives about 5,000 monthly pageviews. Display ads through Mediavine generate roughly $500 per month.
- **Affiliate links**: I insert Amazon affiliate links for gardening tools. Click‑through rates average 2%, resulting in $150 per month.
- **Digital product**: I repurpose the AI‑generated articles into a 5‑chapter e‑book using Canva. The e‑book sells for $19.99 and has moved 30 units, contributing $600 in revenue (net after platform fees).

## 5. Parallel YouTube channel
I use the same niche to create a YouTube channel. The workflow:
- I feed the article text to a text‑to‑speech tool (Amazon Polly) to generate a 10‑minute narration.
- I feed the narration script to Stable Diffusion for a background video.
- I upload the video to YouTube and schedule it with TubeBuddy.

The channel earns about $300 per month from ad revenue and affiliate referrals.

## 6. Course creation
I bundle the e‑book and a set of video tutorials into a course on Teachable. The course price is $49.99. In the first quarter it attracted 20 students, delivering $999 in gross revenue (net after Teachable fees).

## 7. Tools summary
| Purpose | Tool | Cost (approx.) |
|---------|------|----------------|
| Content generation | OpenAI API | $0.03 per 1,000 tokens |
| Image creation | Stable Diffusion (local) | $0.02 per image |
| Workflow automation | Zapier (Free tier) / Make | $0–$20 per month |
| Site platform | WordPress + LiteSpeed Cache | $5–$10 per month (hosting) |
| Newsletter | Ghost (Pro) | $10 per month |
| Video narration | Amazon Polly | $0.001 per 1,000 characters |
| Video editing | DaVinci Resolve (free) | $0 |
| Course hosting | Teachable | 5% of sales
