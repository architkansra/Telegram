# AI agent workflows

# Building Reliable AI Agent Workflows Without the Chaos

I spent three weekends cleaning up an agent that could search a product catalog, create a cart, and submit an order. It worked in demos. In production it hallucinated SKUs, retried the same failed API call eleven times, and once tried to “help” by changing a shipping address. The fix was not a better prompt. The fix was treating the agent like a small distributed system with strict contracts.

This is the workflow I now use for task-oriented agents. It is slower to build than a single prompt with tools, but it fails in ways I can see and repair.

## Start with a workflow, not autonomy

Most agent tasks do not need open-ended reasoning. They need a predictable path with a few decision points. Before adding an LLM, I write the happy path as a plain diagram:

1. Receive user request.
2. Classify intent.
3. Gather required facts.
4. Propose one action.
5. Validate the action.
6. Execute it.
7. Summarize the result.

If a step cannot be described in one sentence, it is probably two steps. I also define the allowed tools before I write any prompt. For an order assistant, the tool list might be only `search_products`, `get_product`, `create_cart`, `add_item`, and `submit_order`. Five tools. Not twenty.

A useful rule: if the agent can call a tool, the tool must return a structured result, not prose. The model can read prose, but my validation code cannot.

## Define one explicit state object

I keep agent state in a single object that every node reads and writes. Nothing hidden in chat history. A typical state looks like this:

```json
{
  "user_goal": "buy two black XL hoodies under $80 total",
  "intent": "purchase",
  "constraints": {
    "max_budget": 80,
    "quantity": 2,
    "size": "XL",
    "color": "black"
  },
  "facts": {
    "candidates": [],
    "selected_product_id": null,
    "cart_id": null
  },
  "plan": [],
  "next_action": null,
  "status": "gathering",
  "tool_calls": 0,
  "errors": []
}
```

The LLM is not allowed to overwrite arbitrary fields. Each node has a narrow job. The classifier writes `intent`. The searcher writes `facts.candidates`. The planner writes `next_action`. This makes debugging much easier because I can print the state before and after every node.

## Make tools boring and idempotent

The biggest improvement came from making tools less “smart.” A tool should do one thing, accept typed inputs, and return a receipt.

Bad tool:

```python
def update_cart(item_description: str):
    # model describes item; tool searches and adds
```

Better tool:

```python
def add_item(cart_id: str, product_id: str, quantity: int):
    # returns {"cart_id": ..., "line_item_id": ..., "quantity": ...}
```

I also add idempotency keys for write actions. If the agent retries `add_item`, the second call should not create a duplicate line. For payments or order submission, I require a human approval node before execution.

Every tool returns three fields:

- `ok`: boolean
- `data`: object or null
- `error`: string or null

The agent never has to guess whether a tool failed. If `ok` is false, the workflow routes to error handling instead of continuing.

## Separate planning from execution

I do not let the model call tools directly in a free loop. Instead, I ask it to propose the next action as JSON:

```json
{
  "action": "search_products",
  "arguments": {
    "query": "black hoodie XL",
    "max_price": 40
  },
  "reason": "Need candidates within half the budget."
}
```

Then a validator checks the proposal:

- Is the action in the allowlist?
- Are required arguments present?
- Are values within allowed ranges?
- Is the tool call budget exhausted?
- Does the action duplicate a recent failed call?

Only after validation does the executor run the tool. This adds latency, but it prevents the most common failure mode: the model inventing a parameter name or calling a tool with incomplete data.

The planner sees the current state, not the entire conversation. I summarize the conversation into constraints and facts. Full chat logs are useful for debugging, but they make planning noisy and expensive.

## Keep memory layered

I use three memory layers:

1. **Working state**: the JSON object above, updated during the run.
2. **Session summary**: a short paragraph of what the user wants and what has been tried.
3. **Long-term memory**: retrieved facts with source references, such as past orders or saved preferences.

I do not store raw transcripts in
