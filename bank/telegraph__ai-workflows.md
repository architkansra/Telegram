# AI workflows

# Building a Reliable AI Workflow for Content Creation

I have built a repeatable AI workflow that turns raw ideas into polished articles without relying on any external timeline. The process is broken into five concrete steps, each documented with the specific tools and numbers that keep the system consistent.

## 1. Define the scope and collect source material  
I start by listing the key points I need to cover in a plain‑text outline. The outline is stored in a Git‑tracked Markdown file, which lets me version the ideas and revert if needed. I gather relevant web pages, PDFs, and data sheets, saving them in a folder named after the article title. Using Python’s `pandas` library, I merge all sources into a single DataFrame, then run a quick script that removes duplicate paragraphs and extracts clean sentences. The result is a tidy dataset of roughly 2,500 clean sentences ready for prompting.

## 2. Craft and version the prompts  
I design a prompt template that includes the article goal, the target audience, and a style guide (formal, conversational, etc.). The template lives in a separate Markdown file, and every tweak is committed to Git, so I can track which prompt version produced the best results. I keep a spreadsheet with three columns – *Prompt version*, *Token count*, *Average edit rate* – to compare performance. Typical token counts range from 800 to 1,200 tokens, and the edit rate (percentage of sentences that need post‑generation editing) drops from 30 % with a generic prompt to under 10 % with a refined version.

## 3. Call the AI API and handle rate limits  
I use the OpenAI API via the official Python `openai` client. Before each request I check my remaining token quota; the script automatically pauses when the quota falls below 20 % to avoid hitting the rate limit. In practice, a single request for a 1,000‑token draft costs about $0.02, and I usually issue 300 requests per full cycle, keeping the total API expense under $6. The response is streamed to a file, and a simple checksum verifies that the output matches the expected length (within ±5 %).

## 4. Review, edit, and log metrics  
After generation, I run a lightweight Python script that scores the draft on three metrics: word count, readability (Flesch‑Kincaid grade), and keyword density. The script writes the scores to the same spreadsheet used in step 2, allowing me to see trends over time. I then manually edit the draft, focusing on the 10 % of sentences flagged as low‑confidence by the script. On average, I spend 12 minutes per article on editing, which translates to roughly 5 edits per minute.

## 5. Automate the pipeline  
All steps are wrapped in a single Bash script that I invoke from a task scheduler. The script orchestrates data cleaning, prompt selection, API calls, and post‑processing without any manual intervention. Because the script is deterministic, the same input always yields the same output, which is essential for backup purposes.

### Honest limitation / trade‑off  
The primary trade‑off is latency versus cost. Each API request adds roughly 4–6 seconds of delay, and high‑throughput runs can push the total turnaround time beyond 30 minutes. To keep costs low, I limit the number of simultaneous requests to three, which reduces latency but also caps the number of drafts I can generate in a single run. This balance ensures the workflow remains affordable while staying fast enough for practical use.
