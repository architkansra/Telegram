# AI agent workflows

# AI Agent Workflows

I design AI agents that automate repetitive tasks across multiple platforms. Below is the workflow I follow, the tools I use, and a concrete limitation I accept as part of the trade‑off.

## 1. Define the core objective  
I start by writing a one‑sentence statement of the agent’s purpose.  
Example: “Extract product prices from retailer webpages and store them in a CSV file.”  
The statement is kept short to avoid ambiguity, which reduces the chance of the agent drifting off‑track.

## 2. Choose the language model  
I use the OpenAI GPT‑4 API via the official Python client.  
- **Model:** `gpt-4o-mini` (32 k token context)  
- **Rate limit:** 60 requests/minute (my subscription)  
- **Cost:** $0.0005 per 1 k tokens  

## 3. Set up the framework  
I build the agent with LangChain, which handles prompt templating, memory, and tool integration.  
- **Version:** LangChain 0.2.12  
- **Python:** 3.11  
- **Virtual environment:** `venv` with `requirements.txt` pinned to exact versions.

## 4. Create the prompt template  
I craft a prompt that includes:  
1. System role: “You are a concise data‑extraction assistant.”  
2. User instruction: “Given the HTML of a product page, return a JSON object with fields `name`, `price`, and `currency`.”  
3. Output format: “Respond ONLY with the JSON object, no additional text.”  

I test the prompt with 10 sample pages and verify that the JSON is valid 95 % of the time. Invalid responses are filtered out by a post‑processing step.

## 5. Integrate the extraction tool  
I use BeautifulSoup for HTML parsing and a custom function `parse_price`.  
- **Function length:** 12 lines  
- **Runtime:** average 45 ms per page  

I wrap the parser as a LangChain tool so the agent can call it when needed.

## 6. Define the chain of actions  
The agent follows these deterministic steps:  
1. Receive the target URL.  
2. Retrieve the page HTML via a GET request (using `requests` with a 10‑second timeout).  
3. Pass the HTML to the LLM with the prompt template.  
4. If the LLM returns malformed JSON, invoke the parser tool again.  
5. Write the final JSON line to `output.csv`.  

I log each step with a timestamp (ISO‑8601 format) to a separate log file; the log size stays under 2 MB per day.

## 7. Deploy and monitor  
I host the script on a small Docker container (2 CPU, 4 GB RAM) on a cloud VM.  
- **CPU usage:** peaks at 70 % during batch runs.  
- **Memory usage:** stable at ~1.5 GB.  
- **Monitoring:** I use Prometheus to scrape metrics and set alerts for failure rates > 2 %.  

## 8. Scale the workflow  
When the request volume reaches 5,000 pages per hour, I add a second container behind a load balancer.  
- **Container count:** 2  
- **Load balancer:** round‑robin distribution.  
- **Result:** processing time per page drops from 120 ms to 70 ms, while cost per 1 k tokens remains constant.

## 9. One honest limitation  
The main trade‑off I accept is **latency versus cost**. To keep the cost below $0.02 per request I limit the LLM’s context to 4 k tokens, which sometimes forces the agent to truncate the prompt or skip detailed instructions. This results in a 15 % increase in parsing errors on complex pages, requiring occasional manual re‑runs.

---

By following these concrete steps and using the specific tools listed, I can reliably build AI agents that perform data extraction, classification, or any other repetitive digital task. The workflow remains effective regardless of when it is read, and the limitation noted ensures transparency about the compromise between speed and expense.
