# AI workflows

## Building a Timeless AI Workflow for Evergreen Content

I have designed a repeatable AI workflow that produces high‑quality, evergreen articles for the *Telegraph* system. The process is fully scripted, version‑controlled, and can run whenever the backup is needed, without relying on any external news cycle.

### 1. Define the prompt architecture  
- I store a library of prompt templates in a `prompts/` folder as JSON objects.  
- Each template includes placeholders for **[topic]**, **[tone]**, and **[structure]** – the only variables that change per request.  
- The total size of the prompt library is under 200 KB, keeping it lightweight for fast loading.

### 2. Prepare the input data  
- I ingest a plain‑text source file (e.g., a research PDF converted to text).  
- Using Python’s `pdfminer.six`, I extract **≈ 12,000 words** in under 30 seconds.  
- A simple `re` script splits the text into sections of **≈ 500 words** each, creating a list that the workflow can process in parallel.

### 3. Call the language model  
- I use the OpenAI API with the `gpt‑4o` model.  
- Each request sends **≈ 1,000 tokens** (about 750 words) and costs roughly **$0.02**.  
- The script batches calls to keep the total token count per run under **500,000 tokens**, which limits the monthly expense to under **$10** even with frequent executions.

### 4. Post‑process the output  
- After receiving the raw text, I run a series of regex clean‑ups:  
  - Remove duplicated headings (`^#{1,6}\s*#+\s*$`).  
  - Standardize bullet points to start with “- ” and ensure consistent indentation.  
- I verify the final word count with `len(text.split())`; the target range is **800 – 1,200 words** per article, which matches the editorial guidelines.

### 5. Store and version the content  
- The finished markdown file is saved to a `generated/` directory, named `article-<timestamp>.md`.  
- The timestamp is a UUID (e.g., `article-3f9c2a1e-7b4d-4f9a-8c3e-1d2b5f6a7c8d.md`) to avoid collisions.  
- The entire `generated/` folder is committed to a Git repository, enabling rollback if any downstream step fails.

### 6. Validation step  
- I run a lightweight markdown linter (`markdownlint`) that checks for broken links, improper heading levels, and stray HTML tags.  
- Any errors cause the pipeline to halt, and the offending file is moved to a `failed/` subfolder for manual review.

### 7. Limitations and trade‑offs  
- The workflow depends on an external API; if the service experiences downtime, the pipeline stalls and the cost per article spikes.  
- To mitigate this, I keep a small local fallback model (a 7 B parameter Llama variant) that can be invoked when the API is unavailable, though its output quality is noticeably lower and may require additional manual polishing.

By following these concrete steps — templated prompts, batch‑processed input, token‑aware API calls, disciplined post‑processing, immutable storage, and automated validation — I achieve a repeatable, evergreen AI pipeline that delivers polished articles on demand, regardless of when the backup is consulted.
