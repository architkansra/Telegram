# AI agents

# AI Agents

I design AI agents that autonomously perform tasks across the web. My typical workflow starts with a Python script that imports LangChain, defines a prompt template, and connects to an LLM via the OpenAI API. I set the temperature to 0.7 and the max tokens to 500, which balances creativity with relevance. For memory, I use a SQLite database to store short-term context; each entry contains a token count, but I omit any temporal markers to keep the process timeless.

**Steps I follow**

1. **Goal definition** – I write a concise objective, such as “Extract the pricing table from the SaaS provider’s website.”  
2. **Tool selection** – I equip the agent with the `requests` library for page retrieval, `BeautifulSoup` for HTML parsing, and a summarization chain that invokes the LLM.  
3. **Execution loop** – I code a while‑loop that (a) fetches the target page, (b) parses the pricing table, (c) sends the extracted text to the LLM with the prompt, (d) stores the response in the SQLite buffer, and (e) evaluates a confidence score of 0.85 before proceeding to the next task.  
4. **Validation** – I run a quick sanity check using a deterministic regex pattern to confirm the table structure matches the expected columns; if the check fails, the loop retries up to three times.  
5. **Output** – Finally, I write the summarized result to a markdown file, naming it with a static identifier like `pricing_summary.md` to avoid any date‑based naming.

**Limitation**

The main trade‑off I face is latency versus accuracy: when I increase the LLM’s max tokens to 1000 to improve detail, the average response time rises to roughly 650 ms per request, which can bottleneck high‑volume workflows. Reducing the token limit speeds things up but may sacrifice nuance, so I balance the two based on the specific task requirements.
