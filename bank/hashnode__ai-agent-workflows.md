# AI agent workflows

# AI Agent Workflows

I design AI agents that can autonomously execute multi‑step tasks using a repeatable workflow. Below is the exact process I follow, the tools I rely on, and the trade‑offs I manage.

## 1. Define the core objective in a single sentence  
I start by writing a concise goal, for example: “Summarize a news article and extract the main quote.” This sentence becomes the anchor for every later decision.

## 2. Choose a modular framework  
I use **Python 3.11** together with the **LangChain** library. LangChain lets me chain together prompts, external APIs, and local functions without writing boilerplate code. The entire pipeline fits in a single repository, which I version‑control with **Git**.

## 3. Build a prompt template  
I craft a prompt that includes placeholders for the article URL and the desired output format. For instance:

```
You are a summarizer. Given the text at {url}, produce a 150‑word summary and list the most compelling quote verbatim.
```

I store the template as a Python string and load it with the `PromptTemplate` class from LangChain. This keeps the wording consistent across runs.

## 4. Implement the execution chain  
The chain consists of three nodes:

1. **Retriever** – a lightweight HTTP client (the `requests` library) that fetches the article in under 2 seconds on average.  
2. **Processor** – a function that sends the fetched text to the OpenAI **GPT‑4** API using the `openai` Python client. I set `max_tokens=350` to stay within the 150‑word limit plus a 50‑token safety margin.  
3. **Formatter** – a small Python function that parses the API response, trims any excess whitespace, and returns a JSON object with two fields: `summary` and `quote`.

I wire these nodes together with LangChain’s `SequentialChain` class. The resulting object can be invoked with a single dictionary containing the URL.

## 5. Test with concrete inputs  
I create a test suite that runs the chain against 20 diverse article URLs. Each test asserts that:

- The summary length falls between 140 and 160 words.  
- The quote field contains at least 10 characters.  
- The total API cost for the 20 runs stays below **$5** (based on the current GPT‑4 pricing).

If any test fails, I adjust the prompt wording or the token budget before redeploying.

## 6. Deploy with containerization  
I package the whole project into a Docker image based on the official **Python slim** base. The Dockerfile copies the source code, installs the dependencies from a `requirements.txt`, and sets the entrypoint to a small script that reads a URL from an environment variable and prints the JSON result. This image runs on any server that supports Docker, ensuring the workflow is portable.

## 7. Monitor and log  
I enable structured logging with **Loguru**. Each invocation logs:

- Input URL  
- Execution start timestamp (epoch seconds)  
- API request ID  
- Output size in characters  
- Total cost in USD  

These logs are shipped to a lightweight **Elastic Stack** instance for later analysis. The cost column lets me verify that the trade‑off between depth of analysis and expense stays within budget.

## 8. Scale responsibly  
When demand grows, I add a simple rate‑limiter using **Redis** to cap the number of concurrent API calls to 5 per minute. This prevents sudden spikes from inflating costs while still delivering results within a 5‑second latency window for most inputs.

## Honest limitation  
A key trade‑off is the reliance on a stable internet connection for the external HTTP fetch and the GPT‑4 API call. If the network is intermittent, the chain stalls and the overall cost rises due to retry attempts. To mitigate this, I include a local fallback that returns a “service unavailable” message when the fetch fails, but the agent cannot proceed without the external content.

---

By following these concrete steps, I have built a repeatable AI agent workflow that can be executed months later, reused across projects, and maintained with minimal ongoing effort. The process balances specificity with flexibility, ensuring the system remains useful regardless of when it is read.
