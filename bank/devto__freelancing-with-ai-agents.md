# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning raw language models into repeatable services that clients can rely on. Below is the workflow I follow, the tools I use, the rates I charge, and the single trade‑off I keep in mind.

## Define the Service

I start by deciding what concrete output the client needs. Common categories include:

* Automated blog post generation (≈1500 words per article)  
* Code review and refactoring for small Python scripts (≤200 lines)  
* Data extraction from PDFs or CSV files (up to 10 MB)  

For each category I write a short scope document that lists deliverables, revision limits, and turnaround expectations. The document serves as a reference for both me and the client, preventing scope creep.

## Choose an Agent Framework

I use **LangChain** for most projects because it lets me chain prompts, memory, and external tools without writing extensive glue code. For low‑latency tasks I sometimes switch to **Semantic Kernel** when the Azure OpenAI service is the best fit. Both frameworks support:

* Few‑shot prompting with example pairs  
* Prompt templates that I can version‑control in Git  
* Simple callbacks to retrieve cost estimates from the provider’s API  

## Set Up API Access

I keep my API keys in a separate, encrypted file (`.env`) and load them with `python-dotenv`. My typical setup includes:

* **OpenAI GPT‑4** – $0.03 per 1000 tokens for input, $0.015 per 1000 tokens for output  
* **Anthropic Claude 3** – $0.025 per 1000 tokens for input, $0.0125 per 1000 tokens for output  

I calculate expected cost before sending a request by estimating token count (average 4 characters per token). For a 1500‑word article I anticipate roughly 6000 tokens, which translates to about $0.18 in API fees. I pass this estimate to the client as part of the quote.

## Build Prompts

Prompt engineering is where I spend the most time. My process:

1. Write a system prompt that defines tone, style, and constraints (e.g., “Use a conversational tone, keep paragraphs under 4 sentences”).  
2. Add a user prompt that includes the specific request and any required context.  
3. Insert a few‑shot block with 2–3 high‑quality examples that illustrate the desired output format.  
4. Test the prompt locally with a small sample, then iterate based on the output.

I store each prompt version in a markdown file inside a Git repository, which makes it easy to track changes and revert if a revision degrades quality.

## Test and Refine

I run a pilot on a miniature version of the task (e.g., a 300‑word draft) and evaluate:

* **Accuracy** – does the content meet the factual requirements?  
* **Formatting** – are headings, lists, and code blocks correctly rendered?  
* **Latency** – typical response time is 2–4 seconds for a 1500‑word article on my laptop.

If the pilot passes, I scale up to the full scope. I keep a log of token counts and cost per request to spot any unexpected spikes.

## Price the Service

My pricing model combines a base fee for prompt setup and a per‑token rate for execution:

* **Prompt engineering fee** – $30 (covers initial template creation and one round of revisions)  
* **Execution fee** – $0.08 per 1000 tokens (covers both input and output)  

For a typical 1500‑word article (≈6000 tokens), the total comes to $30 + $0.48 ≈ $30.50. I round up to $35 to simplify invoicing.

## Contract and Invo
