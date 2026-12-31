# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice centered on AI agents, using a combination of large language models, prompt libraries, and automation tools. My typical engagement ranges from 8 to 15 hours per week, and I charge $80 per hour for the final deliverable.

## Defining the Service

I start by identifying a narrow problem that can be solved with an agent, such as automated data extraction, code review, or customer support triage. For example, I recently helped a small e‑commerce shop reduce manual product description work by 70 % using a custom agent that scraped supplier pages, generated SEO‑friendly copy, and posted directly to Shopify via the API.

## Building the Agent

1. **Choose a model** – I use OpenAI’s GPT‑4 via the API because it offers reliable reasoning and a well‑documented function‑call interface.  
2. **Set up the framework** – My workflow is built on LangChain (version 0.0.312) and runs inside a Docker container on a Ubuntu 22.04 VM with 8 GB RAM.  
3. **Create prompt templates** – I maintain a Git repository of prompt modules written in Python f‑strings; each module contains a system message, a user message, and optional tool calls. For the e‑commerce task, the prompt includes a “list all products” instruction, a “extract name, price, SKU” directive, and a “format as markdown” rule.  
4. **Integrate tools** – I add a web‑scraping tool (Selenium with ChromeDriver) and a Shopify API client (Python SDK). I also enable GitHub Copilot for inline code suggestions while I write the agent logic.  
5. **Test and iterate** – I run a suite of 30 test cases using pytest, measuring accuracy, latency (average 1.2 s per request), and cost (average $0.02 per 1 k tokens).  

## Pricing and Delivery

I bill per hour because the work involves custom configuration, prompt tuning, and quality assurance. A typical project — say, a 10‑hour engagement — results in a $800 invoice. I deliver a zip file containing the Dockerfile, the prompt repository, a short README, and a video walkthrough (recorded with OBS). The client receives full source code, so they can run the agent on their own infrastructure without additional licensing fees.

## Marketing the Service

I promote my AI‑agent freelancing through a niche LinkedIn group focused on automation, a dedicated page on dev.to where I publish case studies, and a simple landing page built with Hugo that lists service packages and pricing. I also offer a free 30‑minute consultation call to qualify leads, during which I demonstrate a quick proof‑of‑concept using a pre‑built prompt template.

## Honest Limitation

The main trade‑off I face is the need for manual verification. Even though GPT‑4 is powerful, it can hallucinate details such as incorrect product SKUs or outdated API endpoints. To mitigate this, I allocate roughly 20 % of the total project time to spot‑checking the agent’s output and refining prompts. This extra effort reduces profit margin but ensures client trust and prevents costly rework.

## Tools Summary

- **Programming language:** Python 3.11  
- **Framework:** LangChain 0.0.312  
- **Model:** OpenAI GPT‑4 (API)  
- **Scraping:** Selenium 4 + ChromeDriver  
- **API client:** Shopify Python SDK  
- **Version control:** Git (GitHub)  
- **Testing:**
