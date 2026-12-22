# Freelancing with AI agents

# I Built a Freelance Workflow Around AI Agents — Here's What Actually Earned Money

Most freelancers treat AI like a fancy autocomplete. I spent three months doing the opposite: I built agent loops that did the boring middle of client work while I stayed on the parts that actually require judgment. My revenue didn't double overnight, but my hourly rate effectively went up because the same projects took fewer hours.

Here's the honest breakdown of what worked, what I charge, and where it falls apart.

## What I Mean by "AI Agent" (Not a Chatbot)

A chatbot waits for you to ask a question. An agent takes a goal, breaks it into steps, executes them, checks its own work, and loops until it finishes or gets stuck.

In practice, for me that means a pipeline of chained prompts with tool use — web search, file reading, code execution — plus a critic step that rejects bad output. I run these on Claude and GPT-4 class models through API calls, orchestrated with LangChain on some projects and plain Python functions on others. The model itself matters less than the loop you wrap around it.

## The Three Services I Actually Sell

I narrowed down to three offerings after testing a dozen. Each one has a clear input, a clear output, and a price that doesn't require me to lie about how long it takes.

**1. Data extraction and structuring — $150–$400 per job**

Clients give me messy PDFs, scraped HTML, or a folder of invoices. I build an agent that extracts fields, normalizes them, and outputs a clean CSV or JSON schema. A typical job: 200 invoices with inconsistent vendor names and date formats. The agent handles field extraction; I write the validation rules and spot-check 10% of rows.

Time spent: about 2 hours including setup. Without agents this was a 6-hour slog.

**2. First-draft technical writing — $0.15–$0.30 per word**

Not "AI writing." I charge for drafts that have already passed through an agent pipeline: outline generation, research pass with citations, section drafting, then a separate critic agent that flags unsupported claims. I rewrite the intro and conclusion myself, fix the voice, and verify every factual statement.

The critic agent is the part clients actually pay for. Anyone can prompt a draft. The loop that catches hallucinations is the product.

**3. Codebase documentation — $500–$1,500 per repo**

I point an agent at a repository, it builds a dependency map, identifies undocumented public functions, and drafts docstrings plus a README section. I review for accuracy — agents reliably get function signatures right and reliably get intent wrong — then deliver.

## The Workflow That Made It Repeatable

Every project follows the same five steps. Skipping step 3 is where I wasted the most money early on.

1. **Define the output schema before touching any model.** If you can't write down what "done" looks like as a JSON schema or a template, the agent will wander.
2. **Build the happy path with a single prompt.** Get one clean example working end to end.
3. **Add a critic loop.** A second prompt, often a different model, that checks the output against the schema and the source. Reject and retry up to three times.
4. **Cap the retries and fail loudly.** After three failures, stop and surface the problem to me. Don't silently ship garbage.
5. **Log everything.** Every prompt, every intermediate output, every retry. When a client asks "why does this row say X," you need the trail.

## Pricing: How I Stopped Undercharging

My first month I charged hourly and lost money on the setup time. Now I price by deliverable, and I build in a "setup fee" of $50–$100 on every project that covers the schema work and prompt tuning. Clients accept this because the total is still lower than the manual alternative, and I don't eat the cost of the first iteration.

I also stopped offering "AI consulting" as a vague service. Nobody buys that. They buy "clean CSV of your invoices" or "documented repo." Sell the outcome.

## The Honest Limitation

Here's the part I don't put in the proposal: agents are unreliable on tasks that require understanding *intent* rather than *pattern*. They will confidently extract a field from the wrong part of a document because the format looks similar. They will write a docstring that describes what a function does but not why it exists. They will pass a critic check that is checking the wrong thing.

The failure mode isn't "the AI is dumb." The failure mode is "the AI is plausible." Plausible output gets shipped. Plausible output is what costs you a client.

My mitigation: I never let an agent output reach a client without a human review pass on a sample, and I'm explicit in my contracts about what's reviewed and what isn't. I also keep a "known failure" log per client type — invoices from certain vendors, codebases in certain languages — so I know where to look first.

## Tools I Actually Use

- **Claude and GPT-4 via API** — model choice depends on the task; I run both in parallel on extraction jobs and take the one that passes validation
- **LangChain** — for multi-step pipelines where I need tool use
- **Pydantic** — for schema validation on agent output; if it doesn't validate, it doesn't ship
- **Python + pandas** — for the cleanup layer after extraction
- **Notion** — for the client-facing deliverable and my internal logs

## If You're Starting This Week

Don't build a generic "AI agent service." Pick one vertical — invoices, or one type of documentation, or one content format. Build the pipeline once, run it five times for paying clients, and let the repetition tell you where it breaks. The money is in the boring, repeatable, slightly ugly work that clients hate doing. Agents are good at that. They're bad at the interesting parts, and that's actually fine — the interesting parts are where you charge the most per hour.

If you're a developer thinking about this: your advantage isn't that you can prompt better. It's that you can write validation code. That's the moat. Anyone can write a prompt. Almost nobody writes the Pydantic schema that keeps the prompt honest.
