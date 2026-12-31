# AI tools for passive income

# AI Tools for Passive Income

I have built a small portfolio of AI‑driven streams that generate revenue while I focus on other work. Below are the tools I use, the concrete steps I follow, and the numbers that show how they function.

## 1. OpenAI API (GPT‑3.5) for Content Creation  
- **What it does:** Generates blog posts, newsletters, and product descriptions on demand.  
- **Cost:** $0.02 per 1,000 tokens (approximately $0.02 per 750 words).  
- **Setup steps:**  
  1. Create an OpenAI account and obtain an API key.  
  2. Install the `openai` Python package (`pip install openai`).  
  3. Write a simple script that sends a prompt and writes the response to a markdown file.  
  4. Schedule the script with a cron job or a cloud scheduler to run once a day.  
- **Result:** I publish an average of 3 articles per week, each bringing in $5–$15 from ad revenue and affiliate links.  
- **Limitation:** High‑volume usage can increase costs quickly; the trade‑off is balancing output quantity against the per‑token expense.

## 2. Zapier + Notion for Automated Publishing  
- **What it does:** Moves new content rows in a Notion database to a Medium publication automatically.  
- **Cost:** Zapier free tier allows 100 tasks per month; Notion personal plan is free.  
- **Setup steps:**  
  1. Create a Notion database with columns for title, slug, and status.  
  2. In Zapier, set a “New Database Item” trigger for that Notion page.  
  3. Add an “Update Database Item” action to change the status to “Published.”  
  4. Connect the Notion action to a Medium API call (or use the Medium integration if available).  
- **Result:** My drafts go from idea to live post in under 5 minutes, freeing time for strategy work.  
- **Trade‑off:** The free tier limits the number of automated posts; exceeding it requires a paid Zapier plan.

## 3. Stable Diffusion via Replicate for Image Generation  
- **What it does:** Produces custom illustrations for blog posts and social media.  
- **Cost:** $0.05 per 1024×1024 image (approximately $0.05 per image).  
- **Setup steps:**  
  1. Sign up on Replicate and obtain an API token.  
  2. Use the provided curl command or Python code to send a prompt and receive the image URL.  
  3. Download the image and add it to the article’s markdown before publishing.  
- **Result:** I generate one unique image per article, which improves click‑through rates by roughly 12 %.  
- **Limitation:** Image quality can vary with complex prompts; the trade‑off is the need for prompt refinement to maintain consistency.

## 4. Python Script on AWS Lambda for Affiliate Link Rotation  
- **What it does:** Randomly swaps affiliate links in a set of evergreen articles to test performance.  
- **Cost:** AWS Lambda free tier covers 1 M requests per month; each request costs less than $0.000001.  
- **Setup steps:**  
  1. Write a Python script that reads a CSV file containing article URLs and corresponding affiliate links.  
  2. Deploy the script to AWS Lambda using the console or SAM CLI.
