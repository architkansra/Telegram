# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning language models into reliable tools for clients. Below is the workflow I follow, the tools I use, the rates I charge, and the trade‑off I manage.

## Defining the Service  
I specialize in automated content creation and data extraction. For example, I deliver blog‑post drafts, product descriptions, or CSV‑to‑JSON pipelines on demand. I start each engagement by clarifying the output format, word count, and any domain‑specific constraints.

## Building Prompt Templates  
I create reusable prompt templates in plain text and store them in a Git repository. A typical content‑generation template looks like:

```
You are a professional copywriter. Write a 300‑word article about {topic} for a {audience}. Use a friendly tone, include two SEO keywords, and end with a call‑to‑action.
```

I version these templates, test them with sample inputs, and track token consumption. A 300‑word draft usually consumes about 2,000 tokens, which translates to roughly $0.08 in API fees at the current rate.

## Setting Up the API  
I use the OpenAI API (GPT‑4) for high‑quality text generation and the Anthropic API for code‑focused tasks. I keep API keys in environment variables and call the models via a lightweight Python script that handles retries and rate‑limit back‑off. For local testing, I run a LangChain chain that chains a summarizer, a paraphraser, and a fact‑checker before returning the final output.

## Pricing Model  
I bill per hour for consulting work and per‑project for deliverables. My standard rate is $60 per hour, and I quote $200 for a 300‑word article, which includes prompt engineering, API costs, and a 24‑hour turnaround. For code generation, I charge $80 per hour and a flat $300 for a fully functional script with unit tests.

## Client Interaction  
I use a simple web form built with Streamlit to collect client specifications, then automatically generate a proposal PDF. Communication happens over email and a shared Slack channel. I set clear milestones: draft delivery, client feedback, final revision, and payment upon acceptance.

## Tools and Libraries  
- **LangChain** for prompt chaining and output filtering  
- **OpenAI API** (GPT‑4) and **Anthropic API** (Claude) for model access  
- **GitHub Copilot** for code suggestions during development  
- **Streamlit** for client‑facing interfaces  
- **Pandas** and **SpaCy** for data preprocessing in extraction pipelines  

## Workflow Steps  
1. **Clarify requirements** – capture scope, format, and deadline in a short brief.  
2. **Select model** – choose GPT‑4 for prose, Claude for code, or a smaller model for low‑cost tasks.  
3. **Create prompt** – adapt a template, test with 5‑10 sample inputs, adjust temperature and max tokens.  
4. **Run prototype** – execute the chain locally, measure token usage, and verify output quality.  
5. **Quote and contract** – send a proposal with cost breakdown, define milestones, and obtain a signed agreement.  
6. **Deliver** – generate the final output, run a quick manual review, and deliver the file.  
7. **Invoice** – issue a payment request via PayPal or bank transfer once the client approves.  

## Honest Limitation  
The primary trade‑off is the need for continuous prompt
