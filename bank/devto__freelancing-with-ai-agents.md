# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents a few years ago, and the workflow has stayed consistent ever since. Below is the exact process I follow, the tools I use, the numbers that matter, and the single trade‑off I’ve learned to live with.

## 1. Define the Service

I pick a repeatable, high‑value service that can be broken into clear inputs and outputs. My most reliable offering is **automated data extraction and summarization** for small businesses. The client provides a PDF or a website URL, and I deliver a concise, structured summary within minutes.

## 2. Choose the Agent Framework

I use **LangChain** for building the agent because it lets me chain together prompts, external APIs, and simple Python scripts. The core steps are:

1. **Ingest** – read the file or fetch the URL with `requests` or `PyPDF2`.
2. **Parse** – extract raw text using a combination of `pdfminer.six` and `beautifulsoup4`.
3. **Prompt** – feed the extracted text to a language model via the OpenAI API (`gpt‑4o-mini`). I keep the prompt under 200 tokens to stay within cost limits.
4. **Post‑process** – run a small Python routine that formats the output into a JSON structure the client expects.

## 3. Set Up API Access

- **OpenAI API key** stored in a `.env` file and loaded with `python-dotenv`.
- **Rate limit**: I cap my weekly calls at 300 to keep costs predictable (≈ $45 per month).
- **Authentication**: I use API key authentication; no OAuth dance needed.

## 4. Build the Prompt

I design the prompt to request three specific sections:

```
You are a freelance data analyst. Given the following text, produce:
1. A bullet list of the main topics.
2. A short paragraph (max 80 words) summarizing the key insight.
3. A JSON object with fields: "title", "topics", "summary".
```

I test the prompt with 10 sample inputs and record the success rate (92%). This concrete metric keeps me honest about prompt quality.

## 5. Integrate with Client Workflow

- **GitHub repo**: I keep the code in a private repo, versioned with Git. Each client gets a dedicated branch.
- **Zapier**: I connect the repo to a Zapier workflow that sends the final JSON to the client’s Google Sheet automatically. This eliminates manual copy‑pasting.
- **Notion**: I log each project in a Notion database, tagging it with the client name, word count, and API call count. This gives me a quick view of productivity.

## 6. Pricing and Delivery

I charge **$50 per hour** of human oversight (prompt tweaking, result verification). A typical job takes 1.5 hours from ingestion to delivery, resulting in a **$75 fee**. Because the AI does the heavy lifting, my effective hourly rate is much higher, and I can handle **150 jobs per month** without burning out.

## 7. The Honest Limitation

The trade‑off is **hallucination**. Occasionally the language model inserts fabricated citations or misinterprets a nuance, requiring a manual verification step that adds about 10 minutes per job. I mitigate this by:

- Limiting the prompt to factual extraction only.
- Running a secondary check with a different model (e.g., Claude) on a random 20 % sample.
- Keeping the final sign‑off in my hands before sending the result.

## 8. Tools Summary

| Purpose | Tool | Why I chose it |
|---------|------|----------------|
| Orchestration | LangChain | Modular, easy to extend |
| LLM API | OpenAI `gpt‑4o-mini` | Low cost, fast response |
| PDF parsing | pdfminer.six, beautifulsoup4 | Handles scanned and normal PDFs |
| Automation | Zapier | No‑code integration with Google tools |
| Project tracking | Notion | Simple database, quick overview |
| Version control | GitHub | Collaboration‑ready, audit trail |

## 9. Final Thoughts

Freelancing with AI agents works best when the human role is **focused on oversight, quality control, and client communication**. The concrete steps above — clear service definition, a lightweight agent framework, precise prompts, and disciplined cost management — have let me maintain a steady flow of work without relying on fleeting trends. The only unavoidable drawback is the need for occasional manual verification, but the time saved on generation far outweighs that small extra effort.
