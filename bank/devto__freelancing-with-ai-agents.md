# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice where AI agents handle repetitive parts of my workflow, letting me focus on higher‑value creative work. Below is a concrete walk‑through of the system I run, the tools I use, the steps I follow, and the trade‑off I manage.

## Defining the Scope

I start every client engagement by listing tasks that take more than 30 minutes and repeat across multiple projects: data entry, initial research, first‑draft writing, and basic formatting. For a typical web‑content package, these steps consume about 4 hours of my time.

## Choosing the Agent Platform

I use OpenAI’s ChatGPT API through a lightweight wrapper built with LangChain. The wrapper lets me chain prompts, call external tools, and store intermediate results in a Notion database. For orchestration, I rely on Make.com (formerly Integromat) to trigger the agent whenever a new Google Form submission arrives.

## Building the Pipeline (Step‑by‑Step)

1. **Capture the brief** – A Google Form collects the client’s topic, word count, and tone preferences. The form’s webhook feeds directly into Make.com.
2. **Prepare the prompt** – In Make.com, I format a prompt that includes the brief details, a system instruction (“You are a concise, SEO‑friendly writer”), and a list of required sections (introduction, key points, conclusion).
3. **Call the agent** – The Make.com scenario sends the prompt to the ChatGPT API. I set a temperature of 0.7 to balance creativity with consistency.
4. **Post‑process** – The API response is routed to a LangChain agent that extracts headings, checks word count, and flags any missing sections. The agent writes the draft into a Notion page using the Notion API.
5. **Review and refine** – I open the Notion page, run a quick spell‑check, and adjust tone or structure as needed. On average, this review takes 15 minutes per draft.

## Numbers That Matter

- **Hourly rate:** $55 per hour for my consulting time.
- **Time saved:** The AI‑driven pipeline reduces the total drafting time from 4 hours to roughly 45 minutes per project.
- **Cost of API usage:** Approximately $0.12 per 1,000 tokens; a typical 1,500‑token draft costs about $0.18, well below the value of the time saved.
- **Client turnaround:** With the automation in place, I can deliver the first draft within 24 hours of receiving the brief, even when I’m juggling multiple clients.

## Concrete Tools and Settings

- **OpenAI ChatGPT API** – model “gpt‑4o‑mini”, max tokens 2048, temperature 0.7.
- **LangChain** – chains together prompt templates, output parsers, and a Notion memory store.
- **Make.com** – scenario triggers on webhook, handles HTTP requests, and manages error retries.
- **Notion API** – creates and updates pages; I keep a “drafts” database with status tags (pending, reviewed, delivered).
- **Google Forms** – simple front‑end for clients to submit briefs; responses are automatically parsed by Make.com.

## One Honest Limitation

The AI agent sometimes produces factual inaccuracies or misinterprets nuanced client instructions. When that happens, I must spend additional time verifying the output and rewriting sections, which erodes part of the time advantage. To mitigate this, I set a rule: any claim that requires external verification (statistics, dates, technical details) must be cross‑checked before delivery. This extra QA step adds roughly 1
