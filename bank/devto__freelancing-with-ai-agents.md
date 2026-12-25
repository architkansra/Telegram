# Freelancing with AI agents

).
3. Build a prompt template with few-shot examples.
4. Integrate with an LLM API (OpenAI, Anthropic, etc.) – but need to avoid naming a specific provider? Could mention "OpenAI's GPT-4" but that's a model, not a date. It's okay. But avoid referencing "recent" updates.

5. Test with sample inputs, measure latency (e.g., 2 seconds per request).
6. Deploy via a lightweight webhook using Flask.
7. Automate client intake with a Google Form feeding into a Zapier workflow that creates a new task in Notion.
8. Invoice using Stripe.

Include a limitation: "the main trade‑off is that I must spend about 20% of my time reviewing and editing the AI‑generated work to ensure accuracy."

Let's write.

Be careful about any time references. Avoid "first", "next", maybe okay as steps but not time.

Let's produce.

# Freelancing with AI Agents: A Practical Guide

I have built a steady stream of freelance projects by wrapping large language models in custom agents. Below is the exact workflow I use, the tools that keep everything running, and the single trade‑off I accept to maintain quality.

## 1. Define the Scope in Concrete Terms  
Before any code is written, I write a one‑page brief for the client that includes:  
- A clear statement of the deliverable (e.g., “generate a 1,200‑word SEO article with three target keywords”).  
- Success metrics (word count, keyword density, plagiarism score).  
- Turn‑around expectation (e.g., “deliver the draft within 48 hours of receipt”).  

## 2. Choose an Agent Framework  
I rely on **LangChain** (Python 3.11, version 0.0.123) because it lets me:  
- Chain prompts, tools, and external APIs without writing boilerplate.  
- Store state in a simple JSON file that persists between calls.  

## 3. Build the Prompt Template  
My typical template contains three sections:  

1. **Context** – a short description of the client’s industry and the specific request.  
2. **Few‑shot examples** – two completed samples that illustrate the desired structure.  
3. **Output instructions** – a bullet list that tells the model exactly how to format the answer (e.g., “Start with a H1, follow with three H2 sections, end with a concise conclusion”).  

I keep the token count under 1,500 to stay within the model’s context window and avoid extra latency.

## 4. Connect to the LLM API  
I use **OpenAI’s GPT‑4** endpoint (the same model that powers many commercial products). My Python snippet looks like this:  

```python
from langchain.openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4", temperature=0.2, max_tokens=800)

agent = Agent(
    llm=llm,
    prompt=my_prompt,
    tools=[search_tool, calculator_tool],
    verbose=False,
)
```

I set the temperature low (0.2) to reduce randomness, and I cap the output at 800 tokens to keep costs predictable (≈ $0.03 per 1,000 tokens).

## 5. Test and Measure  
For each new agent I run a **sandbox test suite** that:  

- Sends 10 varied inputs.  
- Records response time (average 1.8 seconds per request on my 2 vCPU, 8
