# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide  

I have built a steady stream of income by offering services that rely on AI agents. Below is the exact workflow I follow, the tools I use, and the numbers that show how it works.

## 1. Pick a high‑value niche  
I focus on three areas where a language model can replace repetitive human effort:  

* **Copywriting for marketing emails** – 300‑word drafts in under 5 minutes.  
* **Data cleaning and basic analysis** – CSV files with missing values corrected in seconds.  
* **Prototype code generation** – simple Python scripts that automate file processing.  

Choosing a niche with clear deliverables makes pricing transparent and the client’s expectations easy to meet.

## 2. Set up the agent  
I use **LangChain** to chain prompts and **OpenAI’s GPT‑4** API for the core model. The minimal setup looks like this:

```python
from langchain import LLMChain
from langchain.llms import OpenAI

llm = OpenAI(temperature=0.2, model="gpt-4")
chain = LLMChain(llm=llm, prompt=my_prompt_template)
```

I keep the temperature low (0.2) to reduce randomness, and I store the prompt template in a separate markdown file so I can version‑control it.

## 3. Build a prompt library  
I create a set of reusable prompts, each with:

* **Context** – a short description of the client’s goal.  
* **Instructions** – bullet points that tell the model exactly what to output (format, tone, length).  
* **Examples** – one or two few‑shot examples that anchor the style.  

For email copy, my template includes:

```
You are a seasoned marketer. Write a 300‑word promotional email for a SaaS product that helps small businesses track expenses. Use a friendly tone, include a clear call‑to‑action, and end with a short testimonial.
```

I test each prompt in a sandbox environment before offering it to a client. This step usually takes 2–3 hours per prompt, but the investment pays off in fewer revisions later.

## 4. Create a portfolio and profile  
I host a one‑page website on **GitHub Pages** that shows:

* A short bio (I mention “AI‑assisted copywriter”).  
* Three sample deliverables (one email, one cleaned CSV, one script).  
* A brief description of my process (the steps above).  

On freelance platforms such as **Upwork** and **Fiverr**, I list the same three services, using the exact wording from my prompt library. This consistency helps the algorithm surface my gigs for relevant searches.

## 5. Pricing and delivery  
My rates are fixed per deliverable:

| Service                | Fixed price | Typical turnaround |
|------------------------|------------|--------------------|
| Marketing email (300 w) | $150       | 24 hours           |
| CSV cleaning (1 file)  | $80        | 6 hours            |
| Prototype script (≤200 lines) | $200 | 8 hours            |

I charge a 50 % deposit for first‑time clients and use **PayPal** for instant payment. Invoices are generated automatically via a small Python script that pulls the project ID from the platform’s API.

## 6. Workflow tools  
* **Notion** – I track each job in a Kanban board (To‑Do, In‑Progress, Review, Done).  
* **GitHub** – I keep the prompt files and any code snippets versioned.  
* **Zapier** – I set up an automation that posts a “project completed” notification to my client’s Slack channel once the deliverable is marked Done in Notion.

## 7. Honest limitation  
The biggest trade‑off is the need for **rigorous prompt quality**. Even with a low temperature, the agent can hallucinate data or produce off‑tone copy. To keep my revision time under 20 % of the total project
