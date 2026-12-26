# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I employ AI agents to automate client‑facing tasks such as content generation, data extraction, and basic customer support. My typical workflow consists of three phases.

**Phase 1 – Define the scope**  
I write a concise brief that specifies the desired output format, word count, and any style constraints. I track each project’s requirements in a Google Sheet, noting deliverables and the amount of work allocated.

**Phase 2 – Build the agent**  
I use Python with the LangChain library to chain together prompt templates, external tools, and the OpenAI API. A typical prompt template looks like:

```
You are a freelance copywriter. Produce a 300‑word blog introduction about sustainable living. Use a friendly tone and include a call‑to‑action at the end.
```

I store the template in a JSON file and pass the relevant variables to the API via the `openai.ChatCompletion.create` endpoint. I limit each request to 500 tokens to keep costs
