# AI agent workflows

# I Built a Reliable AI Agent Workflow in a Week—Here's the Exact Setup

I spent about a year treating LLMs like fancy autocomplete: paste a prompt, read the answer, copy the useful part. It worked, but it was slow, and I kept repeating the same scaffolding every time. Eventually I built a small multi-step agent workflow that does the boring parts for me. It's not magic, and it's not autonomous in the sci-fi sense. It's a pipeline of focused steps with guardrails, and it cut my repetitive task time from roughly two hours a day to about twenty minutes.

Here's the exact setup, what each piece does, and where it still breaks.

## What I mean by "agent workflow"

I use the term loosely. There's no single brain making decisions. My workflow is a chain of small, specialized LLM calls, each with one job, connected by plain code. The "agent" part is just the loop: take output, decide next step, call the right tool or model, repeat until done.

The three jobs my workflow handles:
1. Intake: turn messy input (emails, notes, voice transcripts) into structured data.
2. Action: generate a draft deliverable (reply, summary, task list, code change).
3. Review: a second model checks the draft against rules before anything ships.

That's it. Three stages. Anything more complex I split into a separate workflow rather than bloating one.

## The stack

- **Orchestration:** a simple Python script with a `while` loop and a state dict. No framework. I tried a popular agent framework first and spent more time fighting abstractions than building. Plain Python with functions was faster to debug.
- **LLM calls:** two models. A fast/cheap one for intake and review (classification, extraction, rule-checking). A slower, stronger one for generation (drafting, summarizing, code).
- **Tools:** four. A search API, a filesystem reader, a calendar API, and a "send draft to Slack" function. Each tool is a plain Python function with a typed signature and a docstring. That's the entire tool schema; the model reads the docstring to decide when to call it.
- **State store:** a single JSON file per run. Append-only log of every step, input, output, and timestamp. I can replay any run by feeding the log back in.
- **Human gate:** one approval step. Drafts go to a Slack channel; nothing is sent or committed until I react with a specific emoji.

## Step 1: Intake with strict output shape

The intake prompt asks for JSON only, with a fixed schema. I use a JSON schema validator on the response and, if it fails, I retry once with the validation error appended. That single retry pattern eliminated about 90% of malformed outputs.

Example schema I use for email triage:

```json
{
  "sender_type": "customer | vendor | internal | unknown",
  "intent": "question | complaint | request | info | spam",
  "urgency": "low | medium | high",
  "needs_reply": true,
  "extracted_entities": {
    "dates": [],
    "amounts": [],
    "names": []
  },
  "one_line_summary": "string"
}
```

Two details that matter: I give three concrete examples in the prompt (few-shot), and I set temperature to 0. The few-shot examples did more for accuracy than any prompt engineering trick I tried.

## Step 2: Generation with a narrow job

The generation model receives the structured intake output plus the relevant context (thread history, docs retrieved via search). Its prompt is one paragraph describing the deliverable and a handful of rules. I keep prompts under 400 words. Long prompts made the model drift; short, specific ones stayed on task.

For drafting replies, I include a "voice sample"—three past replies I actually wrote. That single addition cut edit time significantly because the tone matched mine instead of generic assistant prose.

## Step 3: Review as a separate model call

This is the piece most people skip, and it's the one that made the workflow trustworthy. A separate, cheaper model gets the draft plus a checklist of rules ("no commitments beyond X," "must reference the original question," "no placeholders like [name]"). It returns pass/fail per rule with a reason. On fail, the draft goes back to generation with the review feedback appended, max two retries. After two failures, it escalates to me with the draft and the failure reasons.

False positives happen—maybe 1 in 8 drafts gets flagged for something harmless. But false negatives (bad drafts passing review) are rare, and that's the direction I want the error to go.

## Tool calling: keep it boring

Each tool has a docstring like this:

```python
def search_docs(query: str, max_results: int = 5) -> list[dict]:
    """Search the internal knowledge base. Use when the user references
    a policy, procedure, or product detail you cannot answer from context.
    Returns list of {title, snippet, url}."""
```

The model decides whether to call it based on the docstring. I cap tool calls at 3 per run to prevent runaway loops. I also log every tool call with inputs and outputs; that log is how I debug when something goes wrong.

## The honest limitation

Here's where it still fails: multi-step reasoning across tools. If a task needs "search, then read three docs, then compare, then write a decision memo," the workflow degrades. The model either over-calls tools or under-calls them, and the intermediate reasoning gets lossy. For those tasks I still do it manually or break it into separate, simpler workflows with me as the glue between steps. I tried letting the agent run longer loops with more tools and it got worse, not better. My current rule: if a task needs more than three tool calls or more than two retries, it's not a good candidate for automation yet.

## Numbers from my usage

- Average run: 4 LLM calls (intake, generation, review, maybe one retry).
- Median end-to-end time: about 8 seconds for a reply draft.
- Cost per run: roughly a few cents, mostly from the generation call.
- Time saved: from ~2 hours/day of manual triage and drafting to ~20 minutes of reviewing and approving.
- Review pass rate on first attempt: around 70%. After one retry, ~92%.

## What I'd do differently starting over

1. Build the review step first. It's the thing that makes everything else trustworthy.
2. Start with one workflow, not five. I built three in parallel and two of them were wrong.
3. Log everything from day one. I added logging after the first week and wished I'd had it for the first week's failures.
4. Keep prompts short. Every word in a prompt is a chance to confuse the model.

## Getting started this week

If you
