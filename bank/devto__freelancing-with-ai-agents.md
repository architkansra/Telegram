# Freelancing with AI agents

# Freelancing with AI Agents

I have been offering AI‑augmented services to clients for several years, and I’ve built a repeatable workflow that lets me deliver results without needing to be online at a specific hour. Below is the exact process I follow, the tools I use, the numbers that guide my pricing, and the honest limitation that shapes every engagement.

## 1. Pick the model and API  

I start by selecting a large‑language model that balances capability and cost. My default is **GPT‑4** via the OpenAI API because it consistently handles reasoning tasks with low latency. The pricing model is $0.03 per 1,000 tokens for input and $0.06 per 1,000 tokens for output, which translates to roughly $0.09 per 1,000 tokens of total traffic. For a typical 5‑minute request that uses 2,000 tokens, the cost is about $0.18.  

If a client needs a more specialized tone, I sometimes switch to **Claude 3** (Anthropic) which costs $0.02 per 1,000 tokens for input and $0.05 for output, giving a lower per‑token price but a slightly higher latency.

## 2. Set up the development environment  

- **Python 3.11** (installed via pyenv)  
- **Virtual environment** created with `python -m venv .venv` and activated  
- **Package versions**: `langchain==0.2.5`, `openai==1.5.0`, `notion-client==2.2.12`, `pydantic==2.5.2`  

I keep a `requirements.txt` file in the project root so the environment can be reproduced instantly.

## 3. Design the agent workflow  

1. **Task definition** – Write a short brief (1‑2 sentences) that describes the client’s goal. Example: “Generate a 500‑word SEO‑optimized blog post about sustainable home gardening.”  
2. **Prompt template** – I store the template in a separate `.py` file, using placeholders like `{topic}` and `{word_count}`. The template includes system instructions, few‑shot examples, and a clear “stop” condition.  
3. **Chain construction** – Using LangChain, I build a `SequentialChain` that first validates the input, then calls the LLM, then runs a post‑processing step (e.g., word‑count check, plagiarism scan).  
4. **State storage** – All intermediate results are written to a **Notion** database via the `notion-client` library. This gives me a searchable log that I can share with the client.  
5. **Loop control** – The chain runs until the post‑processing step returns a success flag, or until a pre‑set token limit (e.g., 8,000 tokens) is reached, at which point the agent raises a “needs human review” flag.  

## 4. Pricing and billing  

I charge a **flat fee** based on an estimated token budget. For a 500‑word post (≈2,500 tokens), I estimate a total cost of $0.23 for API usage plus $0.10 for my time (setup, debugging). I round this to a **$150** flat fee, which covers the API expense and leaves a $50 margin for my expertise.  

If the client prefers an hourly rate, I quote **$50 per hour**. I track actual time spent in a Google
