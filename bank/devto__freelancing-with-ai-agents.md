# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a sustainable freelance practice by wrapping AI agents around my core services. Below is the exact workflow I follow, the tools I use, the rates I charge, and the single trade‑off I manage every day.

## 1. Define the Service Scope  
I start by listing the concrete output a client needs. For example, a blog post of 1,200 words, a CSV report with 5,000 rows, or a weekly social‑media calendar. I write the scope in a one‑page brief that includes:

- Desired word count or data volume  
- Required format (Markdown, Google Sheet, PDF)  
- Any keyword or data source constraints  

## 2. Choose an Agent Framework  
I use **LangChain** to orchestrate the AI agent because it lets me chain prompts, memory, and external tools without writing custom code. The agent runs on the **OpenAI API** (gpt‑3.5‑turbo) for cost‑effectiveness, and I keep a fallback to **Anthropic Claude** for tasks that need longer context.

```python
from langchain import LLMChain
from langchain.llms import OpenAI

llm = OpenAI(temperature=0.7, model_name="gpt-3.5-turbo")
agent = LLMChain(llm=llm, prompt=my_prompt)
```

## 3. Integrate Specific Tools  
The agent can call APIs directly:

- **Scrapy** for web data extraction (e.g., pulling product specs from an e‑commerce site)  
- **Google Sheets API** to write results into a shared sheet for the client  
- **GitHub API** to push the final Markdown file to a repository  

I keep a small utility module that handles authentication tokens and rate‑limit handling, so the agent never stalls mid‑run.

## 4. Build the Prompt  
My prompt template is concise and includes:

- **Context** – a brief description of the client brief  
- **Instructions** – “Extract X, format Y, verify Z”  
- **Output schema** – JSON with fields `title`, `body`, `keywords` for posts, or `row_id`, `value` for data tables  

I test the prompt with 5‑10 sample inputs before handing it to the client, ensuring the agent consistently returns the expected structure.

## 5. Price the Work  
I bill **$50 per hour** for the time I spend supervising the agent and polishing the output. A typical blog post takes me **4 hours** (2 hours to configure the agent, 2 hours to review and edit), netting **$200** per piece. For data reports, I charge **$75 per hour** because the Scrapy setup adds extra effort.

## 6. Deliver and Iterate  
I deliver the final file via a shared Google Drive folder and send a short summary email that lists:

- What the agent produced  
- Any manual edits I made  
- Next steps if the client requests revisions  

I keep a **Git** repository for each project; every revision is a commit, which makes version history transparent for the client.

## 7. The Honest Limitation  
The biggest trade‑off is **API cost**. Each external call — whether to Scrapy, a database, or the LLM itself — consumes tokens that translate into dollars. If the agent loops too many times to refine a result, the bill can spike. To keep expenses predictable, I cap the number of external calls at **15 per project** and log each call’s cost in a spreadsheet. This limitation sometimes forces me to intervene manually, adding a small amount of extra time to the workflow.

## 8. Tools Cheat‑Sheet  

| Purpose | Tool | Why I chose it |
|---------|------|----------------|
| Orchestration | LangChain | Modular, easy to chain prompts and tools |
| LLM Provider | OpenAI API (gpt‑3.5‑turbo) | Low latency, predictable pricing |
| Web Scraping | Scrapy | Mature, handles pagination automatically |
| Data Output | Google Sheets API | Client‑friendly, no local file handling |
| Version Control | Git + GitHub | Transparent history, easy rollback |
| Coding Environment | VS Code | Integrated terminal, extensions for Python and Markdown |

---

By following this repeatable process — defining a clear scope, wiring a LangChain agent to specific tools, pricing by the hour, and capping API spend — I can deliver reliable AI‑augmented freelance work without sacrificing quality. The only constant compromise is balancing automation depth with the cost of the underlying APIs, a trade‑off I manage by setting explicit call limits and always reviewing the output before it reaches the client.
