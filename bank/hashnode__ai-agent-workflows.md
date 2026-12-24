# AI agent workflows

# Building Reliable AI Agent Workflows Without Turning Them Into Chaos

The first time I let an AI agent book a meeting, it booked three. Same person, same slot, three calendar invites. That failure taught me more about agent workflows than any demo ever did.

The problem wasn’t the model. The problem was that I gave it a vague goal, too many tools, and no proof that it had actually done the right thing. After that mess, I started treating agent workflows like small production systems instead of clever prompts. The difference shows up in the details.

## Start With a Task That Has a Clear Finish Line

I no longer build agents around goals like “research competitors” or “handle customer support.” Those phrases hide ten different decisions. Instead, I write a one-sentence completion condition before touching code:

> “Given a company name, produce a JSON object with five fields: industry, estimated employee count, primary product, pricing model, and one source URL. If any field cannot be found, set it to null.”

That single sentence fixes the output shape, the fallback behavior, and the stopping point. The agent knows when it is done because I defined “done” before it started.

## Cap the Toolset Per Step

I used to connect every available tool to every agent and hope the model would choose wisely. It didn’t. In one audit, an agent with twelve tools chose the wrong one four times in a row because three of them did roughly the same thing.

Now I use a simple rule: no step gets more than three tools. If a task needs more, I split it into stages. A research stage might have “search web,” “fetch page,” and “extract pricing.” A writing stage might have “load template,” “insert citations,” and “render Markdown.” The model becomes much more reliable when the choice space is small enough to fit in working memory.

## Give the Agent a Scratchpad, Not Just a Chat History

Long agent runs fail in a predictable way: the model forgets what it already did and repeats work. I fix this by requiring a structured scratchpad after every tool call. A simple Pydantic model works:

```python
class StepResult(BaseModel):
    tool_name: str
    observation: str
    confidence: float  # 0.0 to 1.0
    next_action: str
```

The agent must fill this in before choosing the next step. It costs extra tokens, but it prevents loops. In one internal test, a five-step workflow dropped from an average of 9 tool calls to 5 after adding the scratchpad. Fewer calls meant lower cost and fewer chances to wander.

## Add a Verifier That Cannot Do the Work

The most useful pattern I adopted is separating the worker from the checker. The worker agent gathers information and proposes an answer. The verifier agent only sees the final answer and the raw evidence, never the worker’s reasoning. Its job is to ask three questions:

1. Does the answer match the requested schema?
2. Is every factual claim supported by the evidence?
3. Are there contradictions between sources?

If the verifier fails any check, the workflow returns to the worker with a short repair prompt. I cap this loop at two retries. After two failures, the item goes to a human queue. That cap matters. Without it, agents can argue with themselves indefinitely while quietly burning tokens.

## Put a Human Gate Before Anything Expensive or Public

I keep one human approval point in every workflow that sends email, publishes content, spends money, or touches customer data. Not because the agent is always wrong, but because the cost of one wrong action is usually higher than the cost of one person clicking “approve.”

My rule is simple: if an action is hard to undo, it gets a gate. The gate shows the proposed action, the evidence, and a one-line risk note. Review takes about fifteen seconds per item once the interface is clean.

## Test With Boring Edge Cases, Not Happy Paths

My test set for an agent workflow contains twelve cases. Only two are normal. The rest include:

- A company with no public pricing
- A page that loads JavaScript but has no readable text
- Conflicting employee counts from two sources
- A source URL that returns a 404
- A name that matches three different companies

I run these before changing prompts, tools, or models. If a new model scores higher on the happy paths but fails the edge cases, I don’t switch. Agent reliability is mostly edge-case behavior.

## The Trade-Off I Accept

This approach makes workflows slower to build. A simple agent that “just works” in a demo can take a weekend to harden into something I trust. It also costs more per run because of verification, structured outputs, and retries. I accept that trade because the alternative is shipping something that occasionally produces confident nonsense at scale.

## A Minimal Workflow I Actually Use

For a bounded research task, my final shape looks like this:

1. Receive input and validate it against a schema.
2. Run research with no more than three tools.
3. Write a structured scratchpad after each tool call.
4. Produce a final answer in strict JSON.
5. Run a separate verifier against evidence.
6. Retry twice if needed, then escalate to a human.
7. Log every step, including failures, for replay.

That is not glamorous. It is a small pipeline with clear boundaries. But after watching agents hallucinate three calendar invites, I have more faith in boring pipelines than clever autonomy.
