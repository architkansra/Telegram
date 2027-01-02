# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, using tools like LangChain, OpenAI’s GPT‑4 API, and a custom workflow in Notion. I charge $80 per hour for AI‑augmented services, and my typical project size lands around $2,500. By automating the bulk of research and drafting, I cut client onboarding to a few hours and boosted my effective hourly output by roughly 40%.

**My step‑by‑step workflow**

1. **Scope definition** – I start each client conversation in a shared Notion page, where I capture the brief, key deliverables, and success criteria. I create a prompt template that outlines the structure (introduction, body sections, conclusion) and saves it as a reusable block.

2. **Prompt engineering** – Using LangChain, I chain a “research” node that queries the OpenAI API with a concise prompt (e.g., “Summarize recent trends in remote team management in 150 words”). The response feeds into a “draft” node that generates the full article based on the outline.

3. **Data integration** – For client‑specific data (metrics, quotes, case studies), I write small Python scripts that pull information from Google Sheets via the gspread library, then inject those values into the prompts with placeholders like `{metric}`.

4. **Automation** – Once the draft is ready, Zapier triggers a Google Docs template, populates the placeholders, and sends the final document to the client’s email. I also log the job in a Notion database for invoicing.

5. **Manual review** – Before delivery, I run a quick checklist: verify factual accuracy, ensure the voice matches the client’s brand, and perform a spell‑check. This step typically takes 15‑30 minutes per 2,000‑word piece.

**Concrete tools and numbers**

- **LangChain** (v0.0.312) for prompt chaining  
- **OpenAI GPT‑4** API (128k context window)  
- **Notion API** for client briefs and project tracking  
- **Zapier** to connect LLM output to Google Docs and email  
- **Google Sheets** + **gspread** for dynamic data insertion  

**One honest limitation**

The biggest trade‑off is the need for constant manual verification. AI agents can hallucinate statistics or misinterpret nuanced briefs, which means I must spend additional time reviewing each output. This extra review step reduces the speed advantage but safeguards quality and client trust.

Overall, freelancing with AI agents lets me deliver high‑volume, well‑structured work while maintaining a personal touch through careful prompt design and human editing. The balance between automation and oversight is the core of my sustainable practice.
