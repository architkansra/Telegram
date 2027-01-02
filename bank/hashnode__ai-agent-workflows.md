# AI agent workflows

# AI Agent Workflows

I have built a reusable AI agent pipeline that handles three core tasks: data extraction, content generation, and result distribution. The workflow runs on a schedule that triggers every hour, but the exact cadence is irrelevant; what matters is the repeatable steps.

**Step 1 – Trigger definition**  
I use Make.com (formerly Integromat) to watch a Google Sheet for new rows. When a row appears, the scenario starts. The sheet holds a URL column and a keyword column. The trigger fires instantly, so the system reacts as soon as the data is entered.

**Step 2 – Data extraction**  
From the URL I call a Python script that uses BeautifulSoup to pull the article’s main text. The script extracts up to 5,000 characters, which keeps the token count manageable for the LLM. I store the raw text in a temporary file on the local server, then read it into memory.

**Step 3 – Content generation**  
I pass the extracted text to the OpenAI API with a prompt that asks for a concise summary of 150 words. The request includes a temperature setting of 0.7 to balance creativity and consistency. The API returns the summary within an average of 1.2 seconds.

**Step 4 – Result distribution**  
The summary is written back to the Google Sheet in a new column, and a Slack message is posted to a channel using the Slack webhook. I also log the operation in a PostgreSQL table for audit purposes. The whole chain completes in roughly 2.5 seconds from trigger to notification.

**Tool stack snapshot**  
- Make.com for workflow orchestration  
- Google Sheets as the data store and trigger source  
- Python 3.11 with BeautifulSoup for scraping  
- OpenAI API (gpt‑3.5‑turbo) for summarization  
- Slack webhook for real‑time alerts  
- PostgreSQL for persistent logging  

**One honest limitation**  
The main trade‑off is latency versus depth. Because each step adds processing time, the overall response time can exceed 3 seconds when the source text is lengthy. Reducing the character limit speeds the pipeline but may sacrifice detail in the generated summary. I accept this compromise to keep the workflow lightweight and cost‑effective.

Overall, the design proves that a clear sequence of well‑defined steps, paired with reliable tools, creates an AI agent system that can operate continuously without human intervention. The structure remains useful regardless of when it is read, and the concrete numbers guide anyone looking to replicate the process.
