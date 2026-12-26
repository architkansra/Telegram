# Freelancing with AI agents

# Freelancing with AI Agents

I specialize in using AI agents to deliver freelance services for SaaS blogs, marketing newsletters, and product documentation. My workflow centers on three pillars: a curated prompt library, a lightweight Python automation script, and a client‑facing delivery pipeline.

## Prompt Library

I keep every prompt template in a private GitHub repository, organized by project type. Each template lives in a separate Markdown file, making it easy to version‑control and share. For example, a “blog intro” template might look like:

```
You are a seasoned tech writer. Write a 300‑word introduction for a SaaS product that solves X problem. Use a conversational tone, include a hook in the first sentence, and end with a clear call‑to‑action.
```

I store the token count for each template (average 1,200 tokens) and track usage in a simple CSV. This approach lets me reuse proven structures without reinventing the wheel for each new client.

## Automation Script

I run a Python script on a modest virtual machine (4 vCPU, 8 GB RAM). The script:

1. Reads a CSV of client briefs (each row contains topic, word count, and tone preferences).
2. Selects the appropriate template from the repository.
3. Fills placeholders (e.g., {topic}, {word_count}) using Python’s `str.format`.
4. Calls the OpenAI API with a token budget of 500 requests per day.
5. Writes the raw response to a Markdown file and then pushes it to a Google Doc via the Docs API.

The script processes an average of 30 briefs per day, which translates to roughly 1,500 API calls weekly. My cost per request is $0.02, so my monthly API expense stays under $30.

## Delivery & Pricing

I deliver the final drafts in Google Docs, then convert them to the client’s preferred format (PDF, HTML, or plain text). My pricing model is straightforward:

- **$30 per hour** of client‑facing work (e.g., revisions, feedback incorporation).
- **$50 setup fee** for custom prompt engineering when a client requests a specialized voice or structure.

A typical project (2,000‑word article) takes about 4 hours of my time, resulting in a $120 fee plus the $50 setup, for a total of $170 per deliverable.

## Honest Limitation

The biggest trade‑off is the upfront investment in prompt engineering. Crafting a reliable prompt can require 20‑30 hours of iteration, testing, and fine‑tuning before it consistently produces high‑quality output. While this initial effort pays off with fewer revisions later, it does delay the start of billable work for new clients. Balancing this setup time against the speed of delivery is the key challenge I manage daily.
