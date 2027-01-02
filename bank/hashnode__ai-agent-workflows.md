# AI agent workflows

# I Split One AI Agent Into Four Small Ones and Finally Stopped Babysitting It

For six months I ran a single agent that did everything: it took a customer email, looked up the account, decided what the problem was, drafted a reply, and sometimes executed a refund. It worked in demos. In production it was a daily fire drill. The model would skip steps, hallucinate policy details, or take an action I never authorized. I spent more time reviewing its output than it saved me.

The fix was not a better prompt. It was splitting the work into four small agents, each with one job and a strict tool whitelist. Here is exactly how I wired it, what each piece costs in tokens, and the one trade-off I accepted.

## The four agents

I run them in a small Python service using LangGraph, calling Claude for reasoning and a cheaper model for classification. Each agent has its own system prompt, its own tool list, and its own output schema enforced with Pydantic. Nothing is shared except a thread ID.

1. **Classifier.** Reads the incoming message, returns a category and confidence. Tools: none. It cannot touch anything. Output is `{"category": "billing|technical|account", "confidence": 0.0-1.0}`.
2. **Retriever.** Takes the category and a customer ID, fetches account state and the relevant help articles. Tools: `get_account`, `search_kb`. It returns structured data, never prose.
3. **Planner.** Reads classifier output plus retriever output, produces a plan with explicit steps and a risk label. Tools: none. It is not allowed to call refund or write APIs.
4. **Executor.** Receives the plan, runs only the tools the plan names, and stops if any tool returns an error. Tools: `draft_reply`, `issue_refund`, `escalate_ticket`.

The key rule: the Executor never sees the raw customer message. It only sees the Planner's plan. That single change removed most of the hallucinated actions, because the model making decisions is no longer the same model handling free-form text.

## The wiring

The graph has four nodes and two conditional edges.

- Classifier runs first.
- If confidence is below 0.75, route to a human queue. I set that threshold after logging a week of real traffic; below 0.75 the error rate on category was above 8 percent.
- Otherwise Retriever runs, then Planner, then Executor.
- Executor has a hard cap of three tool calls per run. If a plan needs more, the Planner is supposed to split it into two plans, and the second run waits for the first to confirm.

I store every run as a JSON trace with node name, input, output, token count, and latency. Traces are the only reason I trust this in production. When something goes wrong I can replay the exact inputs through a single node and see where it drifted.

## What it costs

Per resolved ticket, averaged over roughly four thousand runs:

- Classifier: about 320 input tokens, 40 output, ~0.0004 USD
- Retriever: no model cost, just two API calls, ~0.001 USD
- Planner: about 900 input tokens, 250 output, ~0.003 USD
- Executor: about 600 input tokens, 180 output, ~0.002 USD

Total is under half a cent per ticket, plus the cost of the KB search. Latency is around 2.4 seconds end to end, dominated by the Planner. I parallelize nothing because the dependencies are strict, and I would rather have a slow correct answer than a fast wrong one.

## The honest trade-off

Splitting the work raised my token spend per ticket by about 40 percent compared to the single agent. Four prompts means four system prompts, four context windows, and repeated summarization of the same facts. I considered that a bad deal at first.

What I got back was a 90 percent drop in actions I had to reverse manually, and a system I could actually debug. When the single agent refunded the wrong customer, I had no idea which reasoning step failed. Now I open the trace, see the Planner labeled the ticket "billing" with high confidence, and I fix the Planner prompt or the Retriever data. The failure is local.

The trade-off I still live with: latency. 2.4 seconds is fine for email but would be painful for chat. If I ever move this to a real-time channel I will have to cache retriever results and probably collapse Planner and Executor into one step, which reintroduces some of the risk I removed. I have not made that call yet, and I would rather be honest about that than pretend the architecture is free.

## If you try this

Start with the split, not the tools. Pick the one agent that causes you the most review work, list the verbs it uses, and give each verb its own small agent. Add the confidence gate before anything else. Log traces from day one, even if you only look at them when something breaks. And keep the Executor dumb: it should execute plans, not invent them. That is the rule that made the whole thing worth building.
