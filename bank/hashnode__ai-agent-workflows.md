# AI agent workflows

# Building Reliable AI Agent Workflows Without Turning Everything Into an Agent

An AI agent is useful when a task requires a model to choose what to do next, use tools, and adjust based on the results. It is not automatically better than a script or a single model call.

I use agents for bounded workflows where the input can vary but the outcome is clear: triaging a support request, gathering information from approved sources, or preparing a draft for human review. For predictable tasks, I prefer ordinary code. A rule-based script is easier to test, cheaper to run, and less likely to improvise.

Here is the workflow structure I reach for when an agent is justified.

## 1. Define the job and its stopping point

Start with a narrow job description. “Handle customer support” is too broad. “Classify a support message, retrieve the matching help article, and draft a response without sending it” is testable.

I write down four things before choosing a model:

- **Input:** What does the agent receive?
- **Allowed actions:** Which tools may it call?
- **Output:** What must it return?
- **Stop condition:** When is the task complete, or when must it ask for help?

For example, a ticket-triage agent might receive a message and a customer ID. It can search a read-only knowledge base and label the ticket. It returns a category, a short rationale, and either a draft reply or an escalation reason. It cannot change billing details or send a message.

The stop condition matters. Without one, an agent may keep searching, repeat tool calls, or produce an answer even when it lacks enough information.

## 2. Keep the workflow small

A useful starting workflow has three parts:

1. A model interprets the input and proposes an action.
2. Application code validates and runs the action.
3. A model or deterministic formatter turns the result into the required output.

The model should not directly control the whole application. I keep permissions, retries, logging, and business rules in code, where they can be inspected and tested.

A simple tool loop looks like this:

```python
MAX_STEPS = 5

for step in range(MAX_STEPS):
    response = model.respond(
        messages=messages,
        tools=available_tools,
    )

    if response.tool_call is None:
        return validate_final_answer(response.text)

    tool_call = validate_tool_call(response.tool_call)
    result = run_allowed_tool(tool_call)

    messages.append(response.as_message())
    messages.append(tool_result_message(tool_call.id, result))

raise WorkflowLimitExceeded("Agent did not finish within five steps")
```

The important details are not the loop itself. They are the boundaries around it:

- `validate_tool_call` checks the tool name and arguments.
- `run_allowed_tool` enforces permissions and applies timeouts.
- `validate_final_answer` checks that the result matches the expected schema.
- The step limit prevents an unbounded loop.

I also set limits on input size, output size, and tool execution time. A workflow that cannot finish within its budget should fail clearly rather than consume resources indefinitely.

## 3. Give tools narrow, explicit interfaces

Tool design has a large effect on agent reliability. A tool called `do_anything` gives the model too much room to act. A tool called `search_help_articles(query, limit)` is easier to reason about.

I prefer tools that:

- Have one purpose.
- Accept typed, validated arguments.
- Return structured results.
- Expose only the permissions needed for the task.
- Fail with clear errors the workflow can handle.

For example, a search tool could return:

```json
{
  "results": [
    {
      "article_id": "refund-policy",
      "title": "Refund eligibility",
      "excerpt": "Refunds are available for qualifying purchases..."
    }
  ]
}
```

It should not return an unfiltered dump of the entire database. Smaller, relevant results reduce noise and make the agent’s next decision easier to inspect.

For any action that changes external state—sending a message, issuing a refund, deleting a record—I add a separate approval step. In many workflows, the best agent is one that prepares an action for a person rather than carrying it out.

## 4. Treat model output as untrusted input

A model can return malformed JSON, invent a tool name, omit a required field, or provide arguments that do not match the task. I validate every response before using it.

For a structured response, define a schema such as:

```json
{
  "category": "billing",
  "confidence": 0.82,
  "evidence": ["Customer asks about a duplicate charge"],
  "next_action": "draft_reply"
}
```

Then check that:

- `category` belongs to an allowed set.
- `confidence` is a number in the range from 0 to 1.
- `evidence` contains text from the input or retrieved material.
- `next_action` is permitted for this workflow.

A schema check does not prove that an answer is correct. It catches structural problems and blocks some unsafe actions. I still need content-level checks, such as verifying that cited article IDs came from the search tool.

## 5. Separate retrieval from reasoning

When an agent needs internal information, I retrieve relevant material through an explicit search tool rather than asking the model to rely on memory. The search results become part of the workflow state and can be logged or inspected.

For a small knowledge base, a basic sequence is:

1. Normalize the user’s query.
2. Search for a limited number of relevant records.
3. Pass the records, with their IDs, to the model.
4. Ask the model to answer only from those records.
5. Check that any references in the response match retrieved IDs.

This does not eliminate errors. The search can miss a useful document, and the model can misread a result. It does make the information path clearer: I can inspect what the agent actually saw.

## 6. Add retries only for recoverable failures

Retries are useful when a tool fails temporarily. They are not a general cure for a bad workflow.

I distinguish between:

- **Transient errors:** network timeouts or temporary service failures. A limited retry may help.
- **Invalid requests:** malformed arguments or unsupported actions. Retrying the same request usually will not help.
- **Insufficient information:** the agent should ask a question or escalate.
- **Model uncertainty:** the workflow may request human review instead of producing a confident-sounding guess.

For a network call, I might allow two retries with exponential backoff and a total timeout. For an invalid tool call, I return a clear error to the agent once and then stop if it repeats the mistake.

I also make state-changing tools idempotent where possible. If a retry occurs after a timeout, an idempotency key can help prevent duplicate actions.

## 7. Log enough to diagnose failures

A useful trace records the workflow’s inputs and decisions without collecting more personal data than necessary. For each run, I want to know:

- Which workflow version ran.
- Which model and settings were used.
- Which tools were called and with what validated arguments.
- How long each step took.
- Whether the run completed, failed, or
