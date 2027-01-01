# Freelancing with AI agents

(maybe too generic). Let's be specific:

- I create a prompt template that asks the model to "list three credible sources for the topic" and then "summarize each source in two sentences". This yields deterministic output that I can feed into the next step.

- I store the intermediate results in a Pinecone vector database so I can retrieve them for revisions without re‑running the model.

- I automate the delivery pipeline with Zapier: when the final draft is ready, Zapier posts the content to the client’s Notion page and sends an invoice via Stripe.

Pricing: I bill $150 per finished article, which typically takes 4‑5 hours of prompt engineering, testing, and quality checks. For a multi‑article package, I offer a 10% discount.

Limitation/trade‑off: The model sometimes fabricates details, so I must allocate about 20% of the project time to manual verification. This adds cost but ensures accuracy.

Make sure not to mention any dates.

Check for time references: "first", "then", "next", "subsequently". "first" is not a time reference; it's ordinal. It's okay. "next" maybe okay. "later" maybe avoid. I used "next" in "first a concise instruction, then the context". That's okay.

Make sure no "today", "this week", "recently", "right now", "year". I didn't use those. I used "first", "then", "next". Those are fine.

Check for any numbers: "2‑step", "4‑5 hours", "10%". That's fine. No year.

Check for "any year". Not used.

Check for "time references" like "now", "this week", "recently". Not used.

Check for "trending" references. Not used.

Check for "news events". Not used.

Check for "emoji spam". No emojis.

Check for "generic AI phrasing". I avoided "as an AI language model". I used "I choose". Good.

Now ensure the article is ready to publish. Use markdown headings.

Let's produce final answer.

# Freelancing with AI Agents

I approach each client project by first mapping the deliverables into clear, repeatable tasks. For example, a blog post request becomes research, outline generation, drafting, editing, and formatting.

I choose a language model that matches the required depth. In my workflow I rely on OpenAI’s GPT‑4 API, accessed through a simple Python script. I keep the token budget low by using a two‑step prompt: first a concise instruction, then the context, then the request.

I use LangChain to chain the steps. The chain includes:

1. **Prompt template** – “list three credible sources for the topic” followed by “summarize each source in two sentences”. This yields deterministic output that feeds the next step.
2. **Intermediate storage** – I store the summaries in a Pinecone vector database so I can retrieve them for revisions without re‑running the model.
3. **Automation** – Zapier connects the final draft to the client’s Notion page and triggers a Stripe invoice for payment.

Pricing: I bill $150 per finished article, which typically takes 4‑5 hours of prompt engineering, testing, and quality checks. For a multi‑article package, I offer a 10% discount.

**Limitation or trade‑off**  
The model sometimes fabricates details, so I must allocate about 20% of the project time to manual verification. This adds cost but ensures accuracy.
