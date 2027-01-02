# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I start each project by clarifying the exact output the client needs. For example, a blog post outline, a data extraction script, or a weekly report. I ask for concrete details such as word count, format, and any required fields.

## Choosing the right framework  

I use LangChain for building the agent because it offers a clear pipeline for prompts, memory, and tool calls. The library is installed with `pip install langchain` and works with the OpenAI API. I connect to GPT‑4 via the `/v1/chat/completions` endpoint, which costs about 0.5¢ per 1,000 tokens in my usage.

## Building the prompt  

I write a prompt that forces the model to return structured JSON. A typical prompt looks like:

```
You are a freelance assistant. Produce a JSON object with the following keys:
- "summary": a brief description of the requested work
- "details": an array of items, each limited to 150 characters
- "action": the next step the client should take
```

I test the prompt with ten sample inputs and verify that the output matches the schema every time. If any field is missing, I add a fallback instruction.

## Integrating with client workflow  

I set up a simple Slack bot using the Slack SDK. When the client sends a message that contains a trigger word such as “report”, the bot forwards the text to the agent, receives the JSON response, and posts a formatted message back to the channel. The same logic works with email via a Python script that uses the `smtplib` library.

## Pricing and billing  

I bill a flat fee of $150 for a typical 1,000‑word piece, which translates to roughly 75,000 tokens at the current rate. For larger projects I quote per‑token pricing, e.g., $0.0005 per token, and I track usage with a small script that logs the token count after each API call.

## Workflow steps  

1. **Define scope** – write a one‑sentence description of the deliverable and list required fields.  
2. **Select tools** – LangChain, OpenAI API, Slack bot, and a token‑tracker script.  
3. **Create prompt** – ensure the model returns the exact JSON schema.  
4. **Test** – run the agent on a set of dummy inputs, check for consistency.  
5. **Integrate** – connect the agent to the client’s communication channel.  
6. **Review** – before sending the final output, I run a quick manual check for logical errors.  
7. **Deliver and invoice** – attach the JSON or formatted text and send the invoice.

## Honest limitation  

The biggest trade‑off is the need for constant human oversight. AI agents can misinterpret ambiguous language and produce off‑target results, so I must review each piece before it reaches the client. This extra step adds time but protects my reputation.

---

By following these concrete steps and using the tools listed, I have been able to deliver AI‑augmented work to multiple clients while keeping my workload manageable. The process is repeatable, and the only ongoing cost is the time spent on quality control.
