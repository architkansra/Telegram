# Freelancing with AI agents

# Freelancing with AI Agents

I have built a sustainable freelance practice around AI agents, turning raw language models into reliable tools that my clients can trust. Below is the workflow I follow, the tools I use, and the trade‑off I manage every day.

## Define the Scope

Before I write any code, I sit down with the client and clarify the problem. I ask concrete questions such as:

- What is the exact output they need (e.g., a 500‑word product description, a data‑cleaning script, a chatbot response)?
- What quality standards apply (tone, factual accuracy, formatting)?
- What is the budget for both development and ongoing maintenance?

I record these details in a short Notion page, which becomes the reference for every subsequent step.

## Choose the Right Model

I evaluate three options based on cost, latency, and capability:

| Model               | Approx. Cost per 1k tokens | Typical Latency | Strengths                     |
|---------------------|---------------------------|-----------------|------------------------------|
| GPT‑4 (OpenAI)      | $0.03                     | <200 ms         | Highest coherence, strong reasoning |
| Claude 2 (Anthropic) | $0.02                     | ~150 ms         | Good at creative writing     |
| LLaMA 2 (Meta)      | $0.01 (self‑hosted)       | 300‑500 ms      | Full control, no per‑token fee |

For most of my clients, GPT‑4 offers the best balance of quality and speed, so I typically select it unless the budget forces a self‑hosted solution.

## Set Up the Development Environment

1. **Create a virtual environment** with Python 3.11:  
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install --upgrade pip
   ```
2. **Install the core libraries**:  
   ```bash
   pip install openai langchain python-dotenv flask
   ```
3. **Store API keys** in a `.env` file (never commit this file to version control).

## Build the Prompt Template

I craft a prompt that stays consistent across projects. A typical template looks like:

```
You are a freelance copywriter. Write a concise, SEO‑friendly product description for a {product_name} aimed at {target_audience}. The description must be exactly {word_count} words, use a persuasive tone, and include the keywords {keyword1}, {keyword2}. Avoid jargon and keep sentences under 20 words.
```

I keep the template in a separate `prompt.py` file and load it dynamically, which makes it easy to reuse for different clients.

## Test and Iterate

I write a small script that sends a handful of sample inputs to the model and prints the responses:

```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate(prompt, **kwargs):
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        **kwargs
    )
    return response.choices[0].message.content

samples = [
    ("{product_name}", "EcoBottle", "{target_audience}", "environmentally conscious consumers", "{word_count}", 150, "{keyword1}", "reusable", "{keyword2}", "sustainability")
]

for s in samples:
    print(generate(s))
```

I run this test suite on a weekly basis to spot any drift in tone or factual accuracy. When a client reports inconsistency, I adjust the prompt or add a post‑processing step (e.g., a regex check for keyword inclusion).

## Deploy as an API

I wrap the generation function in a minimal Flask app:

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate_endpoint():
    data = request.json
    prompt = data.get("prompt")
    if not prompt:
        return jsonify(error="Missing prompt"), 400
    try:
        result = generate(prompt)
        return jsonify(text=result)
    except
