# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning routine client work into automated services that I can deliver on my own schedule. Below is the workflow I follow, the tools I use, the pricing model I apply, and the single limitation I keep in mind.

## 1. Choose the right tasks  
I look for work that is highly repeatable and can be expressed as a clear prompt. Typical examples include:

- Drafting SEO‑friendly product descriptions for e‑commerce stores  
- Generating boilerplate code snippets in Python, JavaScript, or Rust  
- Summarizing lengthy research papers into concise briefs  

I avoid tasks that require deep contextual understanding of a client’s unique brand voice or that involve sensitive personal data.

## 2. Pick an agent framework  
I use **LangChain** to orchestrate the interaction between the client’s request and the language model. The framework lets me:

- Store prompt templates in separate files for easy reuse  
- Chain multiple model calls (e.g., a draft → a revision → a final proof)  
- Add simple tools such as a calculator or a file‑system reader when needed  

For the model itself I call the **OpenAI ChatGPT API** (gpt‑4o). The cost is roughly $0.02 per 1,000 tokens, which translates to about $0.05 for a 2,500‑token job.

## 3. Build the prompt library  
I keep a collection of prompt templates in a GitHub repository. Each template is a short markdown file that defines:

- The role the model should adopt (e.g., “You are a professional copywriter”)  
- The structure of the expected output (bullet points, JSON, markdown headings)  
- Any constraints (maximum length, word count, style guide)  

I test each template with a sandbox environment before offering it to a client. A typical test runs in under five seconds and costs less than $0.01.

## 4. Set up the delivery pipeline  
Once a template is validated, I integrate it into a simple webhook using **Zapier**. When a client emails a request, Zapier:

1. Extracts the email body  
2. Calls my LangChain endpoint via a REST API  
3. Returns the generated text to the client’s inbox  

The whole flow runs on a free tier of **Render** for the backend service, keeping infrastructure costs near zero.

## 5. Define pricing  
I charge a flat rate per deliverable rather than per hour. For example:

- Product description (≈1,500 tokens): $30  
- Code snippet (≈800 tokens): $15  
- Research summary (≈2,000 tokens): $25  

This pricing model aligns my income with the amount of token usage, which I can estimate beforehand.

## 6. Market the service  
I promote the offering on **dev.to**, **LinkedIn**, and niche Slack communities. My profile highlights:

- The specific tools I use (LangChain, OpenAI API, Zapier)  
- Sample deliverables that showcase quality and speed  
- A short FAQ that explains the token‑based cost structure  

## 7. Honest limitation  
The main trade‑off is **token‑based cost volatility**. If a client asks for extensive revisions or a very long output, the API charge can rise unexpectedly, eating into my profit margin. To mitigate this, I cap the maximum token count per request (e.g., 3,000 tokens) and clearly disclose the cost estimate in the proposal. This limits the scope of work but ensures predictable pricing for both
