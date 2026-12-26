# Freelancing with AI agents

## Freelancing with AI Agents

I have built a sustainable freelance practice by pairing my expertise with AI agents that handle repetitive, well‑defined tasks. Below is the workflow I follow, the tools I use, the rates I set, and the one trade‑off I constantly balance.

### 1. Define the Service Niche  
I focus on three high‑demand services:  
- **SEO‑optimized blog posts** (1500‑2000 words)  
- **Python script generation** (automation, data cleaning)  
- **Product description copy** (e‑commerce, 200‑300 words)  

Each service has a clear deliverable and a measurable word count, which makes pricing straightforward.

### 2. Choose an Agent Framework  
I use **LangChain** to orchestrate calls to the **OpenAI API** (GPT‑4 model). The framework lets me:  
- Chain prompts together (e.g., research → outline → draft)  
- Insert guardrails such as token limits and fallback to a human review step  

My typical chain for a blog post looks like:  

1. **Research Prompt** – “Summarize the top three statistics about remote work in 2023.”  
2. **Outline Prompt** – “Create a H1 heading and five H2 subheadings based on the research.”  
3. **Draft Prompt** – “Write a 1800‑word article using the outline, include a call‑to‑action at the end.”  

### 3. Build a Prompt Library  
I keep a Notion page with **50+ vetted prompts** for each service. For each prompt I note:  

- **Input variables** (e.g., target keyword, audience)  
- **Desired output format** (list, markdown, plain text)  
- **Quality checklist** (keyword density, readability score)  

Before taking a client, I run a **sandbox test** with 5‑10 sample inputs to verify that the output meets my quality standards. This step typically consumes **2‑3 hours** per service.

### 4. Set Pricing Structure  
My pricing model is a blend of **fixed project fees** and **per‑token overhead**:

| Service               | Word Count | Tokens (approx.) | Cost per 1k Tokens | My Fee |
|-----------------------|------------|------------------|--------------------|--------|
| Blog post             | 1800       | 22,500           | $0.10              | $150   |
| Python script         | 300 lines  | 8,000            | $0.10              | $80    |
| Product description   | 250        | 3,500            | $0.10              | $35    |

I calculate the **token cost** first, then add a **150 % markup** to cover my time, research, and the inevitable revisions. For example, a blog post that costs $2.25 in API fees becomes $150 in my invoice.

### 5. Automate Client Intake  
I use a **Google Form** linked to a **Zapier** workflow that creates a new Trello card for each request. The card includes:  

- Service type  
- Word count / line count  
- Keywords or specifications  
- Desired delivery date (client‑provided)  

This automation eliminates manual data entry and lets me start the agent chain within minutes of receiving a request.

### 6. Manage Workflow & Track Hours  
All projects sit in **Trello**; each card has a checklist:  

- Prompt selection  
- API call(s)  
- Review & edit  
- Final delivery  

I log time in **Toggle Harvest**. A typical blog post takes **5 hours** from start to finish, of which **1.5 hours** is pure prompt engineering and API monitoring. The remaining time is spent editing AI‑generated text
