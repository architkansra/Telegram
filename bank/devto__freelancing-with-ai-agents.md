# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, using them to deliver services that would otherwise require a small team. Below is the workflow I follow, the tools I use, the rates I charge, and the honest trade‑off I manage.

## Choosing an Agent Framework  
I start with LangChain because it lets me stitch together prompts, memory, and external tools with minimal code. Installation is a single `pip install langchain` command, and the library works with any LLM provider that offers an API.

## Defining the Agent’s Role  
I decide on a concrete service:  
* **Content creation** – generate blog posts, marketing copy, or technical documentation.  
* **Data analysis** – clean datasets, produce summary tables, and write insights.  
* **Customer support** – draft responses to common inquiries and escalate complex cases.  

For each role I write a short role description that I embed in the prompt template. Example for content creation:  

```
You are a freelance copywriter with 5 years of experience in SEO‑optimized blog posts. Write a 1200‑word article that ranks for the keyword "sustainable marketing". Use a friendly tone and include two statistics from recent industry reports.
```

## Prompt Engineering  
I create a prompt template that includes:  
1. Role description (as above).  
2. Few‑shot examples – two completed outputs that illustrate the desired style and structure.  
3. Parameter settings: temperature 0.7, max tokens 1500, top‑p 0.9.  

I store the template in a JSON file and load it at runtime. This approach lets me reuse the same prompt across multiple clients without rewriting code.

## Connecting to the LLM API  
I use the OpenAI GPT‑4 endpoint because of its reliability and token limits. My API key is stored in an environment variable, and I wrap calls in a try/except block to handle rate limits. A typical request looks like:

```python
from langchain.llms import OpenAI

llm = OpenAI(
    model_name="gpt-4",
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.7,
    max_tokens=1500,
    top_p=0.9
)
```

## Testing in a Sandbox  
Before delivering to a client, I run a quick test in a Replit notebook. I feed the prompt, capture the output, and compare it to a human‑written sample. I look for:  
* Relevance to the keyword.  
* Presence of the required statistics.  
* Coherence across sections.  

If the output fails any check, I adjust the few‑shot examples or tweak the temperature.

## Pricing Model  
I base my rates on the time saved by the agent. For a typical 1500‑word article, the agent generates the draft in 30 seconds, while I would spend roughly 4 hours writing and editing manually. I charge $80 per hour of client‑facing work, so the article costs $320. I keep a 20 % margin for prompt engineering and revisions, resulting in a final price of $384.  

For data analysis, I charge $75 per hour. An agent that cleans a 10,000‑row CSV and produces a summary table takes about 1 hour of my oversight, so the price is $75 plus a $15 prompt‑tuning fee.

## Weekly Routine  
I allocate 4 hours each week to refine prompts, add new few‑shot examples, and monitor API usage. The remaining time
