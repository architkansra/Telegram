# AI agent workflows

# Building AI Agent Workflows That Run Unattended

I stopped treating large language models as chatbots and started treating them as operators. That shift changed everything about how I automate repetitive work. Instead of asking a model to write an email once, I give it a set of tools, a goal, and a loop. It decides what to do, calls a tool, reads the result, and decides again until the task is done.

Here is the pattern I use, with the exact pieces I have found reliable enough to leave running without watching them.

## The core loop

Every agent I build follows the same four-part structure:

1. **Model** – A chat-completion model that can output structured text, usually JSON.
2. **Tools** – Python functions the model can call by name, with arguments it supplies.
3. **State** – A database or file that remembers what happened in previous steps.
4. **Controller** – A loop that feeds tool results back to the model and stops when a condition is met.

Without all four, you have a script, not an agent.

## A concrete example: triaging support tickets

I run this workflow on a queue of customer support emails. The goal is to classify each ticket, pull the customer’s history, draft a reply, and save it for review—without a human reading every incoming message first.

### Step 1: Define the tools

I write plain Python functions and describe them to the model in JSON schema. Three tools cover most of the work:

- `classify_ticket(subject: str, body: str) -> str` – Returns one of: `billing`, `technical`, `account`, `spam`.
- `get_customer_history(email: str) -> list[dict]` – Queries a SQLite database and returns the last five tickets for that address.
- `save_draft(ticket_id: int, draft: str) -> bool` – Writes the proposed reply to a `drafts` table and returns whether the write succeeded.

I keep the tool descriptions short. The model needs to know what the function does and what arguments to pass, not how the SQL query is written.

### Step 2: Write the system prompt

The prompt tells the model how to behave inside the loop. Mine looks like this:

```
You are a support triage agent. Your goal is to process one ticket at a time.
Available tools: classify_ticket, get_customer_history, save_draft.

Rules:
- Always classify the ticket before looking up history.
- Never draft a reply for spam tickets.
- Save every draft using save_draft before finishing.
- Stop after at most 5 tool calls per ticket.
- If a tool returns an error, retry once with the same arguments, then stop.
```

I set temperature to `0.2` so the model picks tools consistently, and I cap the output at `1000` tokens to keep responses short.

### Step 3: Run the loop

The controller in Python looks roughly like this:

```python
import json
from openai import OpenAI

client = OpenAI()
MAX_STEPS = 5

def run_agent(ticket):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Subject: {ticket['subject']}\nBody: {ticket['body']}"},
    ]
    
    for step in range(MAX_STEPS):
        response = client.chat.completions.create(
            model="gpt-4",
            messages=messages,
            tools=TOOL_DEFINITIONS,
            tool_choice="required",
            temperature=0.2,
        )
        
        message = response.choices[0].message
        
        if message.tool_calls:
            for tool_call in message.tool_calls:
                name =
