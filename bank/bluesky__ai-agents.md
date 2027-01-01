# AI agents

# AI Agents: A Practitioner's Guide

I have built and maintained several AI agents for an automated online‑earning platform, and I share the workflow that has proven reliable over many months of operation.

## Define the objective  
My first agent extracts key insights from user‑generated content and posts a concise summary to a partner forum. The goal is to reduce manual review time from an average of 4 minutes per item to under 30 seconds.

## Choose the core model  
I selected OpenAI’s GPT‑4 because it consistently delivers high‑quality reasoning within an 8 k token context, which matches the size of the documents I process.

## Build the prompt template  
I craft a prompt that instructs the model to output exactly three sentences, each no longer than 25 words. I set the temperature to 0.2 and fix the max tokens to 150 to keep responses short and deterministic.

## Integrate external tools  
To enrich the output, I attach three tools:  
1. **Selenium** – scrapes publicly available web pages for context.  
2. **Python calculator** – converts currency values on the fly.  
3. **SQL executor** – queries a small PostgreSQL database for historical metrics.  

Each tool call is wrapped in a function that returns JSON, allowing the LLM to reference structured data without breaking the prompt flow.

## Test and iterate  
I run a test suite of 500 sample inputs, measuring:  
- **Accuracy** – percentage of summaries that correctly capture the main point (target ≥ 92 %).  
- **Latency** – average response time (target ≤ 250 ms).  
- **Cost** – API tokens used per 1,000 requests (target ≤ 15 cents).  

Across the test set, I achieved 94 % accuracy, 210 ms latency, and 13 cents per 1,000 requests.

## Deploy with containerization  
I package the agent in a Docker image that includes the Python runtime, LangChain libraries, and the Selenium driver. The container runs on a Kubernetes cluster with autoscaling set to a minimum of 2 pods and a maximum of 10, ensuring capacity for spikes up to 5,000 concurrent requests.

## Monitor and log  
I enable structured logging to Elasticsearch, capturing request IDs, token usage, and error codes. Alerts trigger if latency exceeds 300 ms or error rates rise above 1 %.

## Honest limitation  
Adding more external tools improves the richness of the output but increases both latency and cost; I must balance detail against the 250 ms response target, which sometimes forces me to omit one of the three tools.

By following these concrete steps and using the specific tools and numbers listed, the agent remains effective regardless of when it is read, and the single trade‑off noted above guides resource allocation decisions.
