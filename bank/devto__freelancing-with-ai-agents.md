# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a freelance practice around AI agents, treating them as junior teammates that handle research, drafting, coding, and data analysis. The workflow is repeatable, the tools are concrete, and the results are measurable.

## Choosing the Right Agent

I start by matching the agent’s strength to the client’s need. For written content, I use GPT‑4 via the OpenAI API. For code generation, I prefer Claude‑3 or a fine‑tuned LLaMA model hosted on RunPod. For data‑driven tasks, I combine the language model with a vector database such as Pinecone to retrieve relevant context.

I evaluate each candidate on three concrete criteria:

1. **Accuracy** – I run a small benchmark (e.g., 10 sample prompts) and record the error rate. My current GPT‑4 benchmark shows a 2 % error rate on factual queries.
2. **Speed** – I measure average response time for a typical request. Claude‑3 averages 1.3 seconds, while GPT‑4 averages 2.1 seconds on the same prompt.
3. **Cost** – I track the per‑token price. GPT‑4 costs $0.0004 per 1 000 tokens, Claude‑3 costs $0.00035 per 1 000 tokens, and the self‑hosted LLaMA model runs at roughly $0.0002 per 1 000 tokens on my GPU instance.

Based on these numbers, I select the agent that offers the best trade‑off for the specific job.

## Setting Up the Toolkit

My technical stack is deliberately simple:

- **API client**: I use Python’s `requests` library wrapped in a small helper class that handles authentication, retries, and token counting.
- **Prompt management**: I keep all prompts in a Notion page, versioned with Git. Each prompt includes a temperature setting (0.2 for factual work, 0.7 for creative tasks) and a clear instruction block.
- **Automation**: Zapier connects the API call to a Google Sheet that logs each job, the prompt used, the token count, and the final price. This sheet feeds directly into my invoicing system.
- **Quality control**: I run a lightweight validation script that checks the output for plagiarism (using Copyscape API) and for code syntax (via `pycodestyle`).

## Building Reliable Prompts

I follow a three‑step template:

1. **Context** – “You are a freelance copywriter with five years of experience in SaaS marketing.”
2. **Task** – “Write a 300‑word blog introduction that highlights the problem of churn for subscription services.”
3. **Constraints** – “Use a conversational tone, include one statistic, and end with a call‑to‑action.”

I test each prompt with a dry run, record the token usage, and adjust the temperature until the output meets my quality threshold. This step typically consumes about two hours per project before I start billing the client.

## Pricing and Invoicing

I price my services based on the combination of agent cost and my time. For a typical blog post:

- **Agent cost**: 15 000 tokens × $0.0004 = $6.00
- **My time**: 3 hours × $80/hour = $240
- **Total charge**: $246

I invoice the client in USD, providing a breakdown that shows the AI expense line item. This transparency has increased my acceptance rate and reduces disputes.

## Managing Workflow and Limits

The most honest limitation I have encountered is the need for human verification. AI
