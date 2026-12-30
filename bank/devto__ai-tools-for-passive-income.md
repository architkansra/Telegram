# AI tools for passive income

# AI Tools for Passive Income

I have built multiple passive income streams by combining large language models with simple automation workflows. Below is a practical, step‑by‑step outline of the tools I use, the concrete numbers that show results, and the one trade‑off I keep in mind.

## 1. Core Stack

| Component | Tool | Why I chose it | Typical cost |
|-----------|------|----------------|--------------|
| Language model | OpenAI GPT‑4 API | High quality text generation and instruction following | $0.02 per 1,000 tokens |
| Prompt orchestration | LangChain | Allows chaining of prompts, data retrieval, and external APIs without writing boilerplate code | Free (open source) |
| Vector storage | Pinecone | Fast similarity search for building a knowledge base that the model can reference | $0.15 per 1,000 vectors + storage |
| Content management | Notion | Easy to structure blog posts, outlines, and SEO metadata; integrates with Zapier | Free tier sufficient |
| Payment processing | Stripe | Handles subscriptions and one‑time payouts; can be triggered via webhooks | Transaction fees only |
| Automation | Zapier | Connects the above services with minimal code; creates triggers when a new article is published or a payment is received | Free tier up to 100 tasks/month |

## 2. Building a Niche Blog

1. **Select a niche** – I focused on “automated gardening tips” because the search volume is steady and the topic allows evergreen content.
2. **Create a knowledge base** – I uploaded 500 gardening articles (public domain) to Pinecone, embedding each with OpenAI’s text‑embedding model. This gives the system a factual reference for every prompt.
3. **Design a prompt template** – Using LangChain, I built a template that:
   - Takes a target keyword.
   - Retrieves the top 5 relevant vector entries.
   - Feeds those snippets into the GPT‑4 prompt, asking for a 600‑word SEO‑optimized post.
4. **Automate publishing** – Zapier watches a Notion page for new draft entries. When a draft is marked “ready”, the workflow:
   - Calls the LangChain pipeline.
   - Sends the generated article to the WordPress REST API (via a simple curl request).
   - Updates the post’s meta fields for SEO.
5. **Monetize** – I added a subscription form powered by Stripe. Every month, subscribers receive a curated “toolkit” PDF that I generate once a quarter using the same pipeline (keyword → article → PDF conversion with Pandoc).

### Numbers I’ve observed

- **Initial setup time:** ~4 hours (mostly writing the prompt template and uploading the knowledge base).
- **Operating cost:** ~ $8 per month for API usage and vector storage.
- **Revenue:** $150 per month from the subscription tier after three months of steady traffic.
- **Traffic source:** Organic search accounts for ~70 % of visits; the rest comes from social shares.

## 3. Creating an AI‑Generated Course

1. **Outline creation** – I used GPT‑4 to generate a 10‑module outline for “automated email outreach”. The prompt asked for a concise learning objective and a list of resources.
2. **Module content** – Each module is produced by a separate prompt that asks for a 1,500‑word lesson, a set of code snippets (Python), and a short quiz. I store the code snippets in a GitHub repo for version control.
3. **Delivery platform** – I host the course on Teachable. Zapier watches a Notion table for new module entries; when a row is marked “ready”, it triggers the GPT‑4 call, writes the markdown file, and pushes a git commit. Teachable imports the markdown automatically.
4. **Pricing** – One‑time price of $49. After the first month, the course has generated $300 in sales with virtually no additional effort.

## 4. Honest Limitation
