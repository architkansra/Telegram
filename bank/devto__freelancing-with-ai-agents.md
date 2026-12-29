# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a steady stream of freelance projects by wrapping large language models in custom workflows. The core of my setup is the OpenAI API, paired with LangChain for orchestration and Pinecone for vector storage. Below is the exact process I follow, the tools I rely on, and the trade‑off I manage every day.

## 1. Define the scope in plain terms  
I start every contract by writing a one‑sentence description of the deliverable. For example, “Generate a Python script that reads a CSV file and outputs a summary report.” This keeps the prompt focused and avoids vague requests that cause endless revisions.

## 2. Craft a reusable prompt template  
I create a template that separates instructions from context. A typical template looks like:

```
You are a Python developer. Write a function that:
- Takes a CSV file path as input
- Calculates total rows, unique values per column, and basic statistics
- Returns a formatted string summary
Use clear comments and type hints.
```

I store this template in a Notion page so I can copy it for each new project without rewriting the instructions.

## 3. Set up the API call  
I use the official `openai` Python client. The code snippet below shows the essential parts:

```python
import openai

client = openai.OpenAI(api_key="YOUR_KEY")
response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a Python developer."},
        {"role": "user", "content": "Write a function that ..."}  # filled with the template
    ],
    temperature=0.2,
    max_tokens=500,
)
```

I lock the `temperature` to a low value (0.2) to keep the output deterministic, which reduces the need for repeated revisions.

## 4. Test with concrete examples  
Before delivering to a client, I run the function against three hand‑crafted CSV files. I compare the AI output with a reference implementation I wrote manually. If the error rate exceeds 5 %, I adjust the prompt or add a few few‑shot examples.

## 5. Integrate into the client’s environment  
For a recent client, I packaged the script as a Docker container. The Dockerfile installs the required packages, copies the script, and sets the entrypoint to the function. This ensures the same environment runs on the client’s server or local machine.

## 6. Price and estimate  
My rate is $30 per hour of human supervision. For a typical script, I estimate 4 hours of prompt engineering, testing, and integration, which comes to $120. I also charge $0.02 per token used by the API; a 500‑token limit per request usually results in a cost of $10–$15 per deliverable. I include these figures in the invoice so the client sees the full picture.

## 7. Honest limitation  
The biggest trade‑off is token cost versus quality. When the prompt requires extensive context, the token count climbs quickly, driving up API expenses. To keep costs predictable, I cap the context length at 3,000 tokens, which sometimes forces me to truncate details and rely on the model’s inference ability. This means I must manually verify the final output, adding a small amount of human oversight.

## 8. Workflow summary  
1. Write a concise deliverable statement.  
2. Use a reusable prompt template.  
3. Call the API with low temperature and a token ceiling.  
4. Test against real‑world examples.  
5. Package the result for the client.  
6. Bill for both human time and API usage
