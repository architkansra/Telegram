# Freelancing with AI agents

## Freelancing with AI Agents

I started freelancing with AI agents by building a small Python service that uses the OpenAI API to handle client requests for data extraction and report generation. The service runs inside a Docker container on a modest VPS that costs $5 per month, and I manage it with GitHub Actions for automated testing.

First, I chose a model that balances capability and cost. Using GPT‑4 via the OpenAI API, I pay roughly $0.02 per 1,000 tokens, which translates to about $5 for a typical 250,000‑token job. For lower‑volume tasks, I switch to GPT‑3.5, which costs about $0.002 per 1,000 tokens, keeping the per‑project expense under $1.

Next, I set up a LangChain framework to orchestrate the workflow. I define a prompt template that takes the client’s brief, extracts key parameters, and calls a series of tools: a web‑scraping function, a spreadsheet parser, and a PDF generator. Each tool is wrapped in a Python class with a clear `run` method, and I inject the LLM response into the next step via a simple chain.

Prompt engineering is the most iterative part. I start with a zero‑shot prompt that asks the model to “list the key data points from the provided website” and then feed that output into a structured parsing step. After a few rounds of testing, I add a few example inputs and expected outputs to reduce hallucinations and keep the formatting consistent. The final prompt looks like this:

```
You are a data extraction assistant. Given the text below, extract the following fields in JSON format: {field_list}. 
Text: {input_text}
```

I store the prompt in a separate YAML file and load it at runtime, making it easy to tweak without redeploying code.

Integrating external tools adds the most value for clients. For a marketing client, I built a scraper that pulls product titles and prices from a public e‑commerce site, passes the raw HTML to the LLM, and then uses a Pandas script to clean and aggregate the data. The whole pipeline runs in under two minutes on the VPS, and I package the result as a CSV file that I deliver via email.

Pricing my services involves a few concrete calculations. For a typical 5‑hour project, I estimate 150,000 tokens of LLM usage, which costs about $3. I add a 30 % markup for overhead and profit, arriving at a quoted price of $4.50. I present the estimate in a short proposal that lists the scope, the expected token count, and the total fee, so clients see the transparency up front.

One honest limitation I’ve encountered is context truncation. The model’s 8,192‑token window forces me to split long documents into chunks, and occasional loss of earlier context can cause the agent to miss important details. To mitigate this, I pre‑process the input by summarizing each chunk and feeding the summaries sequentially, but this adds extra processing time and sometimes reduces accuracy.

Another trade‑off is cost versus latency. Using the largest model yields higher quality but increases token cost and response time, which can affect client satisfaction for time‑sensitive tasks. I balance this by selecting the appropriate model per project and monitoring the average response time, which I keep under 10 seconds for most requests.

Overall, freelancing with AI agents lets me deliver specialized, repeatable work at a fraction of the time traditional methods require. By keeping the technical stack simple, pricing transparently, and acknowledging the limits of context length, I can scale my services without compromising reliability.
