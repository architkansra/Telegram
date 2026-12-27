# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice that pairs human expertise with AI agents to deliver client work faster and at lower cost. Below is the workflow I follow, the tools I use, the rates I charge, and the trade‑off I manage.

## 1. Choose the right AI agent

I rely on the GPT‑4 model via the OpenAI API. The pricing is $0.02 per 1,000 tokens, which translates to about $8 per hour of output after accounting for my markup. I also experiment with Claude 3 via Anthropic's API at a comparable rate, but GPT‑4 remains my primary workhorse because of its broader plugin ecosystem.

## 2. Build reusable prompt libraries

I keep a Git repository that stores prompt templates in Markdown files. Each template uses placeholders such as {{client_name}} and {{topic}}. Before a project starts, I run a quick test suite that checks token usage and cost; a typical 2,000‑token prompt costs $0.04. This practice prevents surprise expenses and ensures consistency across clients.

## 3. Automate the workflow with integration platforms

I connect the AI agent to client‑facing tools using Make (formerly Integromat). For example, when a new project card appears in a Notion workspace, Make triggers the GPT‑4 API, pulls the relevant template, fills in the placeholders, and writes the draft directly into a Google Doc. The entire chain runs in under two minutes and costs roughly $0.06 per project.

## 4. Price the service

My base rate for AI‑augmented copywriting is $120 per hour. Because the AI handles research and first‑draft generation, I can deliver a 1,500‑word article in about three hours, resulting in an effective cost of $8 per 1,000 tokens. I bill clients on a per‑project basis, quoting $600 for a standard blog post that includes research, outline, draft, and two rounds of revision.

## 5. Upsell with specialized agents

For SEO‑focused work, I deploy a custom agent that integrates the Surfer SEO API and the Ahrefs keyword explorer. The agent pulls keyword data, generates an outline, and suggests headings. This adds roughly $150 to the project fee and cuts my research time by 40 %.

## 6. Honest limitation

The biggest trade‑off is the time I spend on prompt engineering. Fine‑tuning a prompt for a niche industry can require 10 % of the total project hours, which eats into profit if the client’s budget is tight. I mitigate this by reusing well‑tested templates and charging a modest “prompt setup” fee for highly specialized requests.

---

By treating the AI as a collaborative partner rather than a replacement, I can take on more clients, reduce turnaround time, and maintain high quality while keeping my own workload manageable. The system is flexible enough to adapt to new niches, and the core principles — clear prompts, automated handoffs, and transparent pricing — remain effective regardless of when the article is read.
