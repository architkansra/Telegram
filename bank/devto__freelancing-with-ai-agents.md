# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a freelance practice around AI agents, and I want to share the exact workflow I use so you can replicate it whenever you need.

## Choosing the Right Agent Framework  
I start by selecting a framework that lets me chain calls to large language models. The tool I rely on most is **LangChain** because it provides clear building blocks for prompts, memory, and tool usage. For the language model itself, I use the **OpenAI API** (GPT‑4) for high‑quality text generation and **Anthropic’s Claude** for cost‑effective summarization. Both services expose a simple per‑token pricing model that I can calculate in advance.

## Defining the Service Offering  
My primary services are:

- **Data extraction** from PDFs and web pages, using a combination of **PyPDF2** and **Selenium** to pull tables and lists.  
- **Content generation** for blogs, marketing copy, and technical documentation, where I craft prompts that steer the model toward the desired tone and structure.  
- **Code review** that flags security issues and suggests refactors, leveraging the model’s ability to read and comment on snippets.

Each service is packaged as a separate agent, so I can market them individually or bundle them for larger contracts.

## Setting Up API Access and Cost Tracking  
I create API keys, store them in a **GitHub Secrets** repository, and use a small Python script to log every request. The script records:

- Number of tokens sent  
- Cost in USD (based on $0.02 per 1,000 tokens for GPT‑4, $0.0015 per 1,000 tokens for Claude)  

By reviewing the log weekly, I keep my per‑project cost under **$15** for most tasks, which lets me price my services competitively.

## Building the Agent  
1. **Prompt design** – I write a base prompt that defines the role (e.g., “You are a concise technical writer”) and include placeholders for input data.  
2. **Chain construction** – Using LangChain’s `PromptTemplate` and `LLMChain`, I connect the prompt to the model and add a simple output parser that formats results as markdown.  
3. **Testing** – I run a set of 20 sample inputs, verify that the output meets quality criteria (accuracy, length), and adjust the temperature setting (0.2 for deterministic output).  

## Automating Client Intake  
I use **Notion** to capture client briefs. A Zapier integration watches the Notion database; when a new entry appears, it triggers the agent via a POST request to a small Flask endpoint I host on **Render**. The endpoint forwards the payload, runs the agent, and writes the result back to a designated Notion page. This automation cuts the hand‑off time from several hours to under five minutes.

## Pricing and Time Management  
My pricing model is based on actual effort:

- **Setup time** – roughly 4 hours to build the initial agent and test it with sample data.  
- **Execution time** – about 1 hour per 5 k tokens processed, which translates to $50 per hour of model usage.  

For a typical 6‑hour project (including client communication and revisions), I charge **$300**. This rate covers my time, the API cost, and a modest profit margin.

## Deliverable Workflow  
After the agent finishes, I:

1. Export the markdown to a PDF using **pandoc**.  
2. Upload the PDF to a shared Google Drive folder.  
3. Send a concise email with the link
