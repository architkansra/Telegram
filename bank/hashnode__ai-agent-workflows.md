# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Guide to Orchestration and State

When I first started building AI agents, I treated them like simple chatbots: send a prompt, get an answer. It worked for a while, until I tried to build something that actually *did* things—like querying a database, formatting the result, and then triggering an email. The moment I added a second step, the hallucinations compounded. The agent would forget the context of the first step or invent data for the second.

That’s when I stopped thinking about "prompts" and started thinking about "workflows."

An AI agent workflow isn’t just a chain of prompts; it’s a structured state machine where the LLM acts as the brain, but the code acts as the nervous system. Here is how I design these workflows to be reliable, testable, and actually useful in production.

## 1. Define the State, Not Just the Output

The biggest mistake beginners make is letting the LLM hold the state. LLMs are stateless by nature. If you want an agent to remember that it has already checked the user’s balance before asking for a PIN, you must store that state externally.

I use a simple JSON object to represent the current state of the workflow. This object travels with every API call.

```json
{
  "user_id": "12345",
  "step": "verify_balance",
  "balance_checked": true,
  "pin_entered": false,
  "context_history": [...]
}
```

By passing this state object into the system prompt, the LLM knows exactly where it is in the process. It doesn’t have to guess. It just reads the state and decides the next action.

## 2. Use Structured Output for Tool Calling

LLMs are great at natural language, but terrible at consistent JSON formatting. When your agent needs to call a tool (like `search_database` or `send_email`), don’t let it generate free-form text. Force it to output structured data.

I use libraries like LangChain or LlamaIndex to define schemas. For example, if the agent needs to search for a product, the schema looks like this:

```python
class SearchQuery(BaseModel):
    query: str
    category: str
    min_price: float
    max_price: float
```

When the LLM responds, the system parses this JSON. If the LLM fails to provide a valid category, the system can catch the error *before* making an API call, saving money and reducing latency.

## 3. Implement Human-in-the-Loop for High-Stakes Actions

Not all actions should be fully automated. If an agent is drafting an email, it’s fine to let it send. If it’s deleting a database table, I want a human to approve.

I implement a `wait_for_approval` step in the workflow. The agent generates the action, returns a `pending_approval` status, and pauses execution. A human reviews the action in a dashboard, and then the workflow resumes.

This is crucial for trust. Users are more likely to adopt AI agents if they know there’s a safety net for expensive or irreversible actions.

## 4. Handle Errors Gracefully with Retry Logic

AI is probabilistic. Sometimes the LLM will return a malformed response. Sometimes the API it calls will timeout. Your workflow must handle these failures without crashing.

I use a retry mechanism with exponential backoff. If a tool call fails, the agent tries again. If it fails three times, it logs the error and returns a human-readable message to the user.

```python
def call_tool_with_retry(tool_name, args, max_retries=3):
    for i in range(max_retries):
        try:
            result = execute_tool(tool_name, args)
            return result
        except Exception as e:
            if i == max_retries - 1:
                return {"error": f"Failed after {max_retries} attempts: {str(e)}"}
            time.sleep(2 ** i)
```

## 5. Monitor and Log Every Step

You can’t improve what you don’t measure. I log every step of the workflow: the input, the state, the LLM’s response, and the tool output. This allows me to debug issues later.

I also track costs. Each step has a token cost. If a workflow is too expensive, I can optimize it by reducing the context window or using a smaller model for simpler steps.

## The Trade-Off: Complexity vs. Flexibility

The main downside of this approach is complexity. You’re no longer just writing prompts; you’re writing code. You need to manage state, handle errors, and structure outputs. This requires more upfront effort than a simple chatbot.

However, the payoff is reliability. A well-structured AI agent workflow feels like a robust application, not a fragile experiment. It’s the difference between a toy and a tool.

Start small. Build one workflow that does one thing well. Then add complexity. Your agents will thank you.
