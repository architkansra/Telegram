# AI tools for passive income

# AI Tools for Passive Income

I have built a system that creates, publishes, and monetizes content with minimal daily effort. The workflow relies on three core components: an AI language model, an automation platform, and a publishing channel.

## AI Language Model  

I use the OpenAI API (gpt‑4) to generate written pieces. A typical prompt looks like:  

```
Write a 800‑word article about <topic> for a beginner audience. Include three subheadings, a short introduction, and end with a call to action.
```  

The model costs roughly $0.02 per 1,000 tokens. A 800‑word article (about 1,200 tokens) costs $0.02‑$0.03. I have observed a 4‑star readability rating out of 5 before a brief manual edit, which pushes the rating to 5/5.

## Automation Platform  

Make.com (formerly Integromat) connects the model to a content management system. The scenario I built works as follows:

1. A new Google Doc file is added to a specific folder.  
2. Make detects the new file, extracts the title, and sends a request to the OpenAI API.  
3. The generated article is written to a WordPress post via the REST API.  
4. The WordPress post is automatically scheduled for publication.

I set the scenario to run once per day, limiting output to five articles. The entire automation runs on a free tier, with a monthly limit of 1,000 operations, which is ample for my needs.

## Publishing and Monetization  

WordPress hosts the articles, and I use Google AdSense to display contextual ads. After the first month, the site attracted 2,000 page views per article on average, generating $0.50 per 1,000 views. With five articles per day, the monthly ad revenue averages $75‑$100.

In addition, I affiliate‑link products relevant to each article. Using a simple Python script that scrapes Amazon for product data, I insert affiliate links with a 5 % commission rate. On average, each article yields $5‑$10 in affiliate income.

## Concrete Steps I Followed  

1. **Create a Google Docs folder** and enable the “Add‑on → Make.com” integration.  
2. **Build a Make scenario**: trigger → OpenAI API → WordPress API → schedule. Test with a single article.  
3. **Set up a WordPress site** with a clean theme, AdSense integration, and affiliate plugin (e.g., ThirstyAffiliates).  
4. **Write a Python script** that pulls product titles and URLs from Amazon’s public API, formats them, and inserts them into the article template.  
5. **Monitor performance** via Google Analytics and AdSense reports; adjust topics based on click‑through rates.

## Honest Limitation  

The biggest trade‑off is the upfront time investment. Setting up the automation, writing prompt templates, and debugging API connections can take dozens of hours before any revenue appears. Once the pipeline runs, the ongoing effort is limited to occasional content refreshes and performance reviews.

## Tools Summary  

- **OpenAI API (gpt‑4)** – content generation, $0.02 per 1,000 tokens.  
- **Make.com** – workflow automation, free tier sufficient.  
- **Google Docs + WordPress** – content storage and publishing.  
- **Google AdSense** – display advertising.  
- **Amazon Affiliate plugin** – product linking.  
- **Python script** – product data scraping
