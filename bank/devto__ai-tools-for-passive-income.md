# AI tools for passive income

# AI Tools for Passive Income

I have built a small automated system that generates a steady stream of income with minimal ongoing effort. Below is a concrete walkthrough of the tools I use, the steps I follow, and the numbers that illustrate the results.

## The Core Stack

1. **OpenAI API (gpt‑4)** – I send prompts to generate short articles, product descriptions, or niche‑specific blog posts.  
   - **Prompt example:** “Write a 300‑word guide on low‑maintenance indoor herbs for beginners.”  
   - **Cost:** $0.02 per 1,000 tokens (roughly $0.50 per article).

2. **LangChain** – I chain the API call with a summarizer and a SEO‑friendly title generator.  
   - **Step:** The raw text is passed to a summarizer that trims it to 250 words, then a title generator creates a headline.

3. **Pinecone** – The finished articles are stored as vectors for semantic search.  
   - **Why:** This lets me retrieve relevant content later for repurposing without manual searching.

4. **Zapier** – I set up a daily trigger that pulls new vectors from Pinecone, creates a social‑media post, and schedules it on Twitter and LinkedIn.  
   - **Action:** Each post includes a short teaser and a link to the full article on my site.

5. **Notion AI** – I use Notion’s built‑in AI to turn the article into a downloadable PDF guide.  
   - **Monetization:** The PDF is offered as a lead magnet; each download triggers an affiliate link that pays a commission.

## Step‑by‑Step Workflow

1. **Define a niche** – I chose “home office ergonomics” because it has steady search interest and affiliate programs.  
2. **Create a prompt library** – I write 10 base prompts covering different angles (e.g., chair selection, desk setup, lighting).  
3. **Automate article generation** – A Zapier workflow runs the prompt through LangChain, which calls the OpenAI API. The output is saved to Pinecone.  
4. **Schedule promotion** – Another Zapier step picks a random article each day, generates a teaser, and posts it to my social accounts.  
5. **Collect leads** – The article page includes a form that captures email addresses. Notion AI converts each new entry into a PDF guide.  
6. **Track earnings** – I monitor affiliate clicks and PDF downloads in a simple Google Sheet. Over the last 30 days, I recorded $275 in commissions with a total spend of $13 on API usage.

## Concrete Numbers

- **Initial setup time:** ~4 hours (installing LangChain, configuring Pinecone, building the Zapier workflow).  
- **Weekly maintenance:** ~1 hour to verify that the API keys are valid and to tweak prompts if traffic dips.  
- **Earnings:** Roughly $250–$300 per month from affiliate links and PDF sales.  
- **Cost:** About $12 per month for API usage and Pinecone storage.

## Honest Limitation

The biggest trade‑off is the need for occasional prompt refinement. If the niche becomes saturated or search trends shift, the generated articles can lose relevance, requiring me to rewrite or replace prompts. This upkeep consumes time that could otherwise be spent on new content ideas.

## Why It Works

- **Automation reduces manual writing:** The AI does the heavy lifting of drafting, while I only verify quality.  
- **Scalable storage:** Pinecone lets me keep thousands of articles
