# Freelancing with AI agents

# Freelancing with AI Agents

I first began freelancing with AI agents by treating them as specialized subcontractors that handle repetitive knowledge work. The core of my setup is a LangChain pipeline that calls the OpenAI API with GPT‑4 for text generation, a GitHub Copilot extension for code suggestions, and a Zapier webhook that posts completed tasks into a Notion board for client review. Below is the exact workflow I follow, the rates I charge, and the trade‑off I manage every day.

## Choosing an Agent Framework  

I experimented with three approaches before settling on a hybrid model:

1. **Pure LLM calls** – simple REST requests to the OpenAI API. This gave fast turnaround but required me to write all prompting logic myself.  
2. **Full‑stack agents** – frameworks such as AutoGPT or BabyAGI. They promised end‑to‑end autonomy but often failed on tasks that needed precise API authentication, so I limited their scope to low‑risk activities like email drafting.  
3. **Orchestrated agents** – LangChain combined with custom tools. This gave me fine‑grained control over data retrieval, file handling, and API key management, which is essential when I deliver code or data analysis to clients.

I now use LangChain for most projects because it lets me plug in a calculator tool, a web‑scraping tool, and a file‑system tool with only a few lines of code. The pipeline looks like this:

```
Prompt → LLM (GPT‑4) → Tool Call (e.g., calculate, fetch) → Post‑processing → Output to client
```

## Defining Service Offerings  

I bundle my services into three packages, each defined by deliverable type and estimated effort:

| Package | Typical Deliverable | Estimated Hours | Hourly Rate | Monthly Revenue (approx.) |
|---------|--------------------|----------------|------------|---------------------------|
| Text Creation | Blog posts, marketing copy, newsletters | 4–6 | $30 | $1,200–$1,800 |
| Code Assistance | Small scripts, API wrappers, bug fixes | 3–5 | $35 | $1,050–$1,750 |
| Data Automation | CSV cleaning, simple dashboards, report generation | 5–7 | $32 | $1,600–$2,240 |

I set the hourly rate based on the client’s budget tier and the complexity of the prompt engineering required. For high‑value clients I add a “review surcharge” of $10 per hour for manual verification of AI output.

## Step‑by‑Step Workflow  

1. **Scope Definition** – I ask the client for a concrete brief, then write a short prompt template that specifies format, tone, and any required libraries.  
2. **Prompt Engineering** – I iterate on the template using Promptfoo, targeting a 95 % success rate on the first run. Typical prompts include placeholders like `{topic}` and `{word_count}`.  
3. **Agent Execution** – The LangChain agent runs the prompt, invokes any needed tools (e.g., `python_repl`, `requests`), and captures the result. I log each run in a Google Sheet with columns for client ID, prompt version, runtime, and cost.  
4. **Human Review** – I allocate 15 % of the total hours to a manual check. For code, I run unit tests; for copy, I verify factual accuracy.  
5. **Delivery** – The final artifact is uploaded to a shared folder on Dropbox, and a Notion card is updated with a link and a brief status note.  
6.
