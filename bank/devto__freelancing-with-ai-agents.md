# Freelancing with AI agents

for style check → Return final text.”  
3. **Automation glue** – Zapier connects my booking form (Google Forms) to a Notion database that tracks each project’s status, and then triggers a Slack notification when the deliverable is ready.  
4. **Version control** – All prompt files live in a private GitHub repository; I tag each version with a semantic label (e.g., “v1‑summarize‑client‑A”). This makes it easy to roll back if a change introduces unwanted behavior.

## Defining the Service and Pricing

I position myself as a “AI‑augmented content specialist.” My standard package delivers a 1,500‑word blog post with SEO metadata, a headline, and three social‑media snippets. I price this at $300 per piece, which translates to roughly $20 per hour when I factor in the 15 hours I spend on prompt design, testing, and quality checks. For larger projects, I quote a flat fee based on word count: $0.15 per word, capped at $1,200 for anything over 8,000 words.

## End‑to‑End Workflow

1. **Client intake** – I send a short questionnaire that captures the topic, target audience, and desired tone. The responses are stored in Notion, and I copy the key points into a prompt template called “ProjectBrief.”  
2. **Prompt engineering** – I spend about 2 hours crafting a prompt that tells the AI to adopt the client’s brand voice, include keyword density, and output the required sections. I test three variations and pick the one that yields the most consistent style.  
3. **Execution** – I run the chain in a Jupyter notebook on my local machine. The notebook logs the token count and the time each step takes; typical total runtime is 6–8 minutes for a 1,500‑word post.  
4. **Human review** – I read the output, flag any factual errors, and re‑run the “fact‑check” sub‑chain that uses a separate GPT‑4 call to verify statements against a list of trusted sources I maintain in a Google Sheet. This step consumes roughly 1 hour.  
5. **Delivery** – The final text is exported as a Google Doc, and I share a view‑only link with the client. I also provide a short “process note” that explains which AI components were used, which helps build transparency.

## Managing Revisions

Clients usually request 1–2 rounds of edits. Because my prompts are deterministic, I can reproduce the same output by re‑running the notebook with a modified “tone” variable. Each revision round adds about 30 minutes of my time, which I include in the hourly rate.

## The Honest Limitation

The biggest trade‑off is the need for constant prompt refinement. AI agents can hallucinate details or misinterpret nuanced instructions, which means I must spend additional time verifying facts and polishing the text. This verification step can double the overall project time, especially for technical topics where accuracy is critical. I’ve learned to mitigate this by building a “fact‑check” sub‑chain and by keeping a curated list of reliable source URLs, but the extra effort is unavoidable.

## Why This Model Works

- **Scalability** – The same prompt library serves multiple clients; I only adjust a few variables.  
- **Predictable pricing** – Because the workflow is repeatable, I can estimate hours accurately and avoid surprise overruns.  
- **Transparency** – Providing a process note shows clients that the work is AI‑assisted but human‑reviewed, which builds trust.

In practice, freelancing with AI agents
