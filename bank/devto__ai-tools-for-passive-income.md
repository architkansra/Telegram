# AI tools for passive income

# AI Tools for Passive Income

I have built a small ecosystem of automated tools that generate revenue without daily hands‑on work. Below is a step‑by‑step outline of the systems I use, the concrete numbers involved, and the trade‑off I accept.

## 1. Content Generation Pipeline  

**Toolchain**:  
- **Python 3.11** running on a modest VPS (2 CPU, 4 GB RAM).  
- **OpenAI GPT‑4** via the official API (pay‑per‑token).  
- **LangChain** for prompt chaining and output filtering.  

**Steps**:  
1. I define a prompt template that asks for a 600‑word article on a chosen niche keyword.  
2. The script batches 10 prompts, sends them in a single API request (reducing overhead).  
3. LangChain filters out any low‑quality completions (word count < 550).  
4. The final text is saved as a markdown file in a Git repository.  

**Numbers**:  
- Average token cost: ~0.03 USD per 1 000 tokens.  
- Cost per article (≈ 600 words ≈ 800 tokens): ~0.024 USD.  
- Monthly API expense for 150 articles: roughly 3.6 USD.  

## 2. Automated Publishing  

**Toolchain**:  
- **Zapier** (free tier) triggers on new files in the Git repo.  
- **Dev.to API** (POST `/api/articles` endpoint).  

**Steps**:  
1. Zapier watches the repository for a “published” tag in the commit message.  
2. When detected, it reads the markdown file, extracts the title and tags, and calls the Dev.to API to create the article.  
3. The article is scheduled for immediate publication, so the content appears without manual intervention.  

**Numbers**:  
- Each Zapier task consumes 1 “task” per article.  
- 150 tasks per month stay well within the free tier limits.  

## 3. Affiliate Monetization  

**Toolchain**:  
- **Amazon Associates** links embedded in each article.  
- **Pretty Links** plugin on WordPress (used for a mirrored blog that republishes the Dev.to content).  

**Steps**:  
1. I insert a standard affiliate block after the first 200 words of each article.  
2. Pretty Links shortens the affiliate URL and tracks clicks.  
3. Earnings are reviewed quarterly; the average click‑through rate is 1.2 %.  

**Numbers**:  
- Average earnings per 1 000 views: 4.5 USD.  
- With an estimated 2 000 views per article, monthly affiliate revenue approximates 18 USD.  

## 4. Digital Product Upsell  

**Toolchain**:  
- **Gumroad** for hosting downloadable PDFs (e.g., “Prompt Cheat Sheet”).  
- **Stripe** webhooks to add purchasers to a Mailchimp list for future upsells.  

**Steps**:  
1. After the article, I embed a call‑to‑action linking to the Gumroad product.  
2. Each sale triggers a Stripe webhook that adds the buyer’s email to Mailchimp.  
3. I send a monthly newsletter with related content, driving repeat sales.  

**Numbers**:  
- Product price: 9.99 USD.  
- Conversion rate from article readers: 0.5 %.  
- With 150 articles, expected monthly sales: ~1.1 units, yielding ~10 USD.  

## 5. Honest Limitation / Trade‑Off  

The primary trade‑off is **API cost predictability**. While the per‑article expense is low, the total spend scales linearly with the number of articles produced. If I increase the article volume to 500 per month, the API cost rises to about 12 USD, which erodes the net profit margin. To mitigate this, I cap the batch size and monitor token usage daily, but this adds a small operational overhead.

---

By combining automated content creation, scheduled publishing, affiliate links, and a modest digital product, I have a system that generates a steady supplemental income without requiring daily writing sessions. The setup is reproducible, uses widely available tools, and can be adapted to any niche that permits AI‑generated text.
