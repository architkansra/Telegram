# Freelancing with AI agents

# Freelancing with AI Agents

I start by identifying a repeatable task that can be broken into clear inputs and outputs. Typical examples include drafting short reports, generating SEO‑friendly blog outlines, or creating simple data visualizations. I then select an AI agent framework that matches the complexity of the work. For most of my projects I use LangChain with the OpenAI GPT‑4 model via the OpenAI API, which costs roughly $0.03 per 1,000 tokens and provides reliable text generation.

## Choosing the Right Agent

I evaluate three criteria before committing:

1. **Task granularity** – The agent must handle well‑defined steps, such as “receive a keyword, produce a 300‑word outline, and return a JSON summary.”
2. **Tool integration** – I need the agent to call external services (e.g., Notion API, Zapier webhook) without manual intervention.
3. **Prompt stability** – I test a few variations and keep the prompt length under 500 tokens to stay within cost limits.

For a recent project I built an agent that takes a CSV file, extracts key metrics, and writes a markdown summary to a Notion page. The workflow looks like this:

```python
from langchain import LLMChain
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
import openai

llm = OpenAI(model="gpt-4", openai_api_key="YOUR_KEY")
template = PromptTemplate(
    input_variables=["data", "output_format"],
    template="""
You are a data analyst. Given the following CSV excerpt:
{data}
Summarize the top three trends in {output_format}.
"""
)
chain = LLMChain(llm=llm, prompt=template)

def run_agent(csv_text, fmt):
    return chain.run(data=csv_text, output_format=fmt)

summary = run_agent(csv_text, "markdown")
```

The code runs in a Docker container, costs about $0.02 per execution, and returns a ready‑to‑publish markdown file.

## Setting Up Your Workflow

I keep the technical stack minimal:

- **API access** – OpenAI GPT‑4 (or an equivalent model) with a paid plan.
- **Orchestration** – LangChain or a lightweight custom script.
- **Storage** – Notion API for deliverables, Google Drive for raw files.
- **Automation** – Zapier or Make.com to trigger the agent when a new file lands in a folder.

The steps I follow are:

1. **Define the input schema** – e.g., a JSON object with `topic`, `word_count`, and `style`.
2. **Write a concise prompt** – I keep it under 300 tokens, using placeholders for variables.
3. **Test with sample data** – I run 10 iterations, record token usage, and adjust temperature (0.2 for deterministic output).
4. **Integrate with a client‑facing portal** – I use a simple Flask endpoint that accepts a POST request, forwards the payload to the agent, and returns the result.

## Pricing and Delivery

I price my AI‑augmented services by the hour, typically $55 per hour, which translates to roughly $0.10 per 1,000 tokens after accounting for API costs. For a 500‑word blog outline (≈ 750 tokens) I charge $12, which covers both my time and the model expense while leaving a modest profit margin.

Delivery is immediate: the client receives a link to the generated Notion page or a downloadable markdown file within seconds of submitting the request. I always include a short “review note” that highlights any assumptions
