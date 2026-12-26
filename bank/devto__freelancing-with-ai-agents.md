# Freelancing with AI agents

# How I Use AI Agents to Ship Freelance Work Without Pretending They Do It All

I take small automation and data-delivery gigs: CSV cleanup, API-to-spreadsheet syncs, internal dashboards, and one-off reporting scripts. The work is repetitive enough that an agent can help, but specific enough that a blind “generate everything” approach usually creates a mess.

My rule is simple: the agent drafts, I own the result.

## The only scope I accept

I do not accept “build me an app.” I accept a one-paragraph brief with three things:

1. Input format
2. Output format
3. Acceptance criteria

A real example: a client sends a messy vendor CSV every Monday, needs a cleaned file with normalized emails, deduplicated rows, and a summary tab. My brief is one paragraph, and the acceptance criteria are five bullet points. That is enough for both the agent and me to know when the job is done.

## The workflow I actually use

I keep a private template repository with the boring parts already solved: logging, config loading, a small CLI, and a standard output folder. The agent does not invent the project. It fills in the gaps.

Here is the sequence:

1. **Plan.** I ask the agent to turn the brief into a task list with file names, function signatures, and test cases. I edit that list before any code is written.
2. **Scaffold.** The agent creates the functions and tests inside my template. It is not allowed to add dependencies without asking.
3. **Run locally.** I execute the CLI against a sample input and inspect the output. This catches the usual issues: wrong date parsing, invented columns, and overconfident assumptions about empty values.
4. **Test.** I run the test suite and add at least one edge-case test the agent missed. Empty input, duplicate headers, and malformed rows are common.
5. **Package.** I write the README by hand, include a sample input and output, and deliver a zip plus a short setup note.

A recent-ish job took roughly 8 hours before I started using agents. With this workflow, the same shape of job usually takes about 2.5 hours of my time. Most of the saved time is not typing; it is avoiding blank-page paralysis and boilerplate.

## The stack

Nothing exotic:

- Python 3.11
- FastAPI for small internal endpoints
- pandas for tabular work
- pytest and ruff for tests and linting
- GitHub Actions for basic CI
- A task-planning agent that produces structured plans before code

I do not let the agent commit directly. It writes to a branch, and I review the diff line by line. The review is where most of the real engineering happens.

## Pricing and scope control

I price these jobs as fixed-scope deliverables, not hourly. A typical CSV/reporting automation lands between $600 and $1,200, depending on edge cases and number of inputs.

I include one revision round in the price. Additional changes are scoped as a new task. That protects me from the classic problem: the client keeps adding “small” requirements because the first version arrived quickly.

The agent makes the first version fast. Fast delivery can accidentally train the client to expect unlimited iteration. Fixed scope prevents that.

## What still breaks

Here is the honest limitation: agents are good at plausible code and bad at remembering constraints. They will write a function that looks right, passes a happy-path test, and silently mishandles a null value from a real client file.

My mitigation is boring but effective:

- I require sample data before writing code.
- I add tests for ugly input, not just clean input.
- I inspect generated diffs instead of trusting summaries.
- I never let the agent talk to production systems.

The trade-off is that I spend more time reviewing than generating. That is still a win for me, but it means “AI freelancer” is not the same as “automatic freelancer.” The human judgment moves from typing to verification.

##
