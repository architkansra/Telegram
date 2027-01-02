# Freelancing with AI agents

# Freelancing with AI Agents

I have been freelancing with AI agents for the past few years, and I’ve learned a workflow that balances speed, quality, and profitability. Below is the exact process I follow, the tools I rely on, and the trade‑offs I manage every day.

## Defining the Scope

Before I open any project, I write a concise brief that specifies:

1. **Goal** – a clear, single sentence description of the deliverable (e.g., “Create a Python script that pulls daily sales data from a Shopify store and generates a CSV report”).  
2. **Constraints** – required libraries, API keys, or environment restrictions.  
3. **Success criteria** – how I will verify completion (unit tests, sample output, client approval).  

I keep the brief under 200 words to avoid scope creep. This discipline has helped me maintain a consistent hourly rate of **$80** without needing to renegotiate mid‑project.

## Setting Up the Environment

I use a reproducible environment to avoid “it works on my machine” issues:

- **Python 3.11** in a **Docker** container.  
- **LangChain** for chaining prompts and external tools.  
- **OpenAI API** (gpt‑4o) for reasoning and text generation.  
- **GitHub Actions** for automated testing before I hand over the code.  

The Dockerfile I start from looks like this:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "-m", "pytest"]
```

I keep the `requirements.txt` minimal: `langchain`, `openai`, `pytest`, and any client‑specific libraries.

## Building the Agent

The core of my service is a **custom AI agent** that can:

1. **Parse** the client’s brief into structured tasks.  
2. **Orchestrate** calls to the OpenAI API, external APIs, or local scripts.  
3. **Validate** results with unit tests or sample runs.  

A typical agent architecture looks like this:

```
User Brief → LangChain Parser → Task Planner → Agent Executor (OpenAI) → Validation Module → Output
```

I use **AutoGPT** as a starting point, then strip out unnecessary modules and inject my own prompt templates. The prompts are deliberately short — around 150 tokens — to keep latency low and costs predictable.

### Example Prompt (≈120 tokens)

```
You are a Python developer. Write a function `fetch_sales(date)` that:
- Calls the Shopify Admin API with the given date.
- Returns a list of dictionaries with keys `order_id`, `total_price`, `currency`.
- Includes basic error handling and logs each request.
Use the `requests` library. Do not include any print statements.
```

## Pricing and Billing

I bill **by the hour**, but I also offer a **fixed‑price bundle** for well‑scoped projects. My typical rates:

- **Standard work**: $80 per hour.  
- **Urgent delivery (≤48 h turnaround)**: $120 per hour.  
- **Fixed‑price bundle**: $2,400 for a complete end‑to‑end solution (includes testing, documentation, and a 2‑week support window).

I track hours in **Toggl**, which automatically syncs with my invoicing system (Wave). In the last quarter, I logged **112 billable hours**, resulting in **$8,960** of revenue.

## Workflow Steps

1. **Kick‑off Call** – 15 min to clarify the brief and confirm constraints.  
2. **Environment Setup** – Fork the repo, spin up the Docker container, and share read‑only access with the client.  
3. **Prototype** – Run the agent for a few hours to produce a minimal viable product (MVP).  
4. **Review & Refine** – Client tests the MVP; I adjust prompts or add missing steps.  
5. **Testing** – I write pytest suites that run in the CI pipeline; the client must approve 100 % pass.  
6. **Documentation** – I generate a short README with usage examples and a requirements file.  
7. **Delivery** – Push the final commit, tag the release, and send the invoice.

Each step typically consumes **2–4 hours** depending on complexity. The prototype stage is where I see the biggest variance in effort.

## Tools and APIs I Use

| Category          | Tool / API                     | Why I Choose It |
|-------------------|--------------------------------|-----------------|
| Orchestration     | LangChain                      | Easy chaining of prompts and tools |
| LLM Provider      | OpenAI GPT‑4o                  | High reasoning ability, predictable token cost |
| API Access        | Shopify Admin API, Stripe API  | Real‑world data sources for client projects |
| Testing           | pytest + GitHub Actions        | Automated verification before delivery |
| Invoicing         | Wave                           | Simple, no‑frills accounting |
| Time Tracking     | Toggl                          | Granular hour logging |

## Honest Limitation / Trade‑off

The biggest limitation I face is **hallucination**: the LLM can generate code that looks correct but contains subtle bugs or insecure patterns. To mitigate this, I run **
