# Freelancing with AI agents

".

Numbers: "I charge $35 per hour", "My average task takes 2 hours", "I reduced manual effort by 45%", "I spent 6 hours setting up the environment", "I used 1500 tokens per project".

Limitation: "The main trade-off is the need for extensive prompt engineering; a poorly crafted prompt can cause the agent to miss subtle client requirements, so I must allocate time for iterative refinement".

Make sure no time references like "lately". Avoid "recently". Use "when I first" maybe okay.

Check for any time words: "first" okay. "when I first" not a date. "over time" maybe ambiguous but could be considered time reference. Safer to avoid "over time". Use "through repeated testing". That's okay.

Check for "today", "this week", "recently", "right now", "any year". Not present.

Now produce final markdown.

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning raw language models into repeatable service offerings. Below is the workflow I follow, the tools I use, and the concrete numbers that shape my pricing.

## Choosing the Right Agent

I start by defining the core task the client needs. Typical projects include:

* Drafting marketing copy (average length 800 words)  
* Generating code snippets for specific libraries (average 150 lines)  
* Summarizing lengthy PDFs (average 30 pages)

For each task I select a model that matches the required language capability. I currently work with:

* **OpenAI GPT‑4** via the API (cost ≈ $0.002 per 1 000 tokens)  
* **Anthropic Claude 3** (cost ≈ $0.0015 per 1 000 tokens)  
* **Mistral 7B** hosted on a local GPU (no per‑token cost)

I run a quick cost estimate before quoting the client. For a 2‑hour copywriting job that consumes 1 200 tokens, the model expense is roughly $0.0024, which I round up to $5 in my invoice to cover API overhead and my time.

## Setting Up the Environment

My development stack is deliberately simple:

* **Python 3.11**  
* **VS Code** with the Python extension  
* **Git** for version control  
* **Docker** to containerize the agent when I need isolation  

I allocate about **6 hours** to spin up a fresh environment: installing the required packages (`langchain`, `openai`, `tiktoken`), creating a virtual environment, and writing a basic wrapper that handles authentication and token counting. The codebase is under **200 lines**, making it easy to hand off to a new client or to reuse across projects.

## Designing the Prompt

Prompt engineering is the most time‑intensive part of my workflow. I follow a three‑step template:

1. **Context** – a brief description of the client’s brand voice and the specific deliverable.  
2. **Task** – a clear instruction such as “Write a 800‑word blog post that introduces the client’s new product, using a conversational tone.”  
3. **Constraints** – word count, inclusion of specific keywords, and any formatting rules.

I iterate on the prompt for **3–4 cycles**, measuring output quality by a simple rubric (relevance, tone, length). This process typically consumes **2 hours** of my time before the first client‑ready draft is produced.

## Execution and Quality Control

Once the prompt is locked, I let the agent run
