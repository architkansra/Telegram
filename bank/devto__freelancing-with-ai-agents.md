# Freelancing with AI agents

# Freelancing with AI Agents

I have built a sustainable freelance practice by wrapping large language models in custom agents that handle client tasks end‑to‑end. Below is the exact workflow I follow, the tools I use, the rates I charge, and the trade‑off I manage every day.

## Selecting a Focus

I specialize in two complementary services:

1. **Copywriting and content generation** – blog posts, product descriptions, email sequences.  
2. **Data extraction and summarization** – pulling information from PDFs, scraping public web pages, creating concise executive summaries.

Choosing a narrow focus lets me reuse prompts and pipelines across multiple clients without reinventing the wheel.

## Building the Agent Pipeline

### 1. Repository Setup
- I create a private GitHub repository for each project.  
- I add a `requirements.txt` containing: `langchain==0.0.314`, `openai==1.36.0`, `tiktoken==0.5.0`, `python-dotenv==1.0.0`.  
- I initialize a `.env` file with the API key and a budget limit (e.g., `OPENAI_API_KEY=sk-…`, `MAX_TOKENS=5000`).

### 2. Core Agent Code
```python
from langchain import LLMModel, PromptTemplate
from langchain.chains import LLMChain
import os

model = LLMModel(model_name="gpt-4", openai_api_key=os.getenv("OPENAI_API_KEY"))
prompt = PromptTemplate(
    input_variables=["topic", "tone", "word_count"],
    template="Write a {word_count}-word piece about {topic} in a {tone} tone."
)
chain = LLMChain(llm=model, prompt=prompt)

def generate_output(topic, tone, words):
    # enforce token budget
    max_tokens = int(words / 4)  # rough estimate
    return chain.run(topic=topic, tone=tone, word_count=words)
```
I run the script on a $10/month DigitalOcean droplet. The container restarts automatically via a simple systemd service, ensuring 24/7 availability.

### 3. Testing and Validation
- I use a small set of test cases stored in `tests/` (e.g., “technology blog post, professional, 500 words”).  
- I verify output quality by checking readability scores (Flesch‑Kincaid > 60) and token usage (stays under the budget).  
- For data extraction, I embed a Pinecone vector store; the cost is $0.02 per thousand vectors, which I track in a Google Sheet.

## Pricing Model

| Service                     | Rate                     | Typical Output                |
|-----------------------------|--------------------------|------------------------------|
| Copywriting (per word)      | $0.02/word               | 500‑word article → $10       |
| Data extraction (per page) | $5/page                  | 10‑page PDF → $50            |
| Custom script development   | $75 per script           | 2‑hour build → $75           |

I invoice via Stripe, generating a PDF receipt automatically from a GitHub Action that runs on merge to `main`. The action pulls the hours logged in Toggl, calculates the total, and sends the invoice to the client’s email.

## Workflow Automation

1. **Client brief** – I capture requirements in a Notion page, tagging the project with a unique ID.  
2. **Prompt engineering** – I write a concise prompt that encodes tone, length, and any
