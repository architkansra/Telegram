# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a steady freelance practice around AI agents, treating them as specialized teammates rather than magic boxes. Below is the workflow I follow, the tools I use, the rates I set, and the one trade‑off I keep honest about.

## 1. Pick a focused agent framework  

I start with **LangChain** because it lets me chain together prompts, memory, and external tools without writing a full‑stack application. I install it via pip, create a simple “agent” that calls the OpenAI API, and wrap it in a Python script. This gives me a repeatable building block for each new client request.

## 2. Define a narrow scope  

Freelancing with agents works best when the task is well‑bounded. My typical scopes include:

* **Data extraction** – pulling tables from PDFs or websites and outputting CSV files.  
* **Report summarization** – turning raw research notes into a 300‑word executive summary.  
* **Basic content drafting** – generating SEO‑friendly blog outlines for niche topics.

I avoid vague requests like “write anything” because the agent’s confidence drops quickly and the revision loop becomes costly.

## 3. Set up API access and cost tracking  

I use **OpenAI’s GPT‑4** for high‑quality reasoning and **Anthropic’s Claude** for cost‑effective summarization. I keep a simple spreadsheet that logs:

| Service | Tokens per request | Cost per 1k tokens | Avg. tokens used | Weekly cost |
|---------|-------------------|-------------------|------------------|------------|
| Summarization | 800 | $0.02 | 1,200 | $0.02 |
| Data extraction | 1,500 | $0.03 | 2,000 | $0.06 |

These numbers let me quote clients with confidence. For a typical summarization project (≈1,200 tokens) I charge **$30** plus a 10 % buffer for unexpected token usage.

## 4. Build the prompt and test  

I craft prompts that include:

1. **Role description** – “You are a concise research assistant.”  
2. **Task specification** – “Summarize the following article in 300 words, preserving all key statistics.”  
3. **Output format** – “Return only the summary, no headings.”  

I run a test suite of 10 sample inputs, record the token count, and verify that the output meets length and style constraints before delivering to a client.

## 5. Price your services  

My pricing model combines **hourly rates** and **project fees**:

* **Hourly** – $75 per hour of client‑facing work (including prompt refinement and quality checks).  
* **Project** – $250 for a 5‑hour summarization job (includes 2 rounds of revisions).  

I calculate the break‑even point by adding my API cost, a 20 % overhead for my time, and the desired profit margin. This approach keeps my rates competitive while covering the variable cost of AI usage.

## 6. Find clients  

I list my services on **Upwork** under the “AI Automation” category and on a niche **Fiverr** gig titled “AI‑Powered Report Summaries – 300 words in 24 h.” I also attend virtual meetups for “knowledge workers” where I mention that I can automate repetitive writing tasks. The key is to highlight the **specific deliverable** rather than the technology.

## 7. Workflow and delivery  

* **Version control** – I keep each project in a private GitHub repo, committing after each major revision.  
* **Testing** – I run a small suite of automated tests (using pytest) that checks word count, presence of numbers, and absence of markdown.  
* **Delivery** – I zip the final CSV or PDF and share a download link via Google Drive, noting the estimated token usage for transparency.

## 8. One honest limitation  

AI agents excel at pattern‑based tasks but **struggle with nuanced judgment**. In a recent client request to evaluate the credibility of a set of research citations, the agent misinterpreted a subtle methodological flaw, requiring me to intervene and redo the analysis. This means
