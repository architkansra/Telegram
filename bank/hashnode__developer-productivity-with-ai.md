# Developer productivity with AI

# Shipping Code Faster: My AI-Assisted Developer Workflow

I used to spend afternoons writing the same boilerplate: CRUD endpoints, repetitive unit tests, and SQL queries that only differed by table names. It was necessary work, but it left little energy for the parts of coding that actually require deep focus.

I treat AI as a pair programmer who never gets tired of writing scaffold code. Here is the workflow I use, the tools I reach for, and where I draw the line.

## Tools I keep open

I run three tools side by side depending on the task:

* **GitHub Copilot** inside my editor for inline completions as I type.
* **Cursor** or a similar AI-enabled editor when I need to refactor across multiple files.
* **ChatGPT or Claude** in a browser tab for architecture questions, regex, and writing test cases from scratch.

I do not pay for every new release. I pick one tool per category and stick with it until the context window or completion quality forces a change.

## Step 1: Generate the skeleton, not the logic

When I start a new endpoint, I write the route signature and the database model first. Then I prompt the AI:

> "Write a Python FastAPI route for creating a user. Include input validation, a database commit, and a 201 response. Use SQLAlchemy 2.0 style."

The output gives me about 70% of the file. I spend the remaining time adjusting error handling and naming conventions to match the rest of the codebase. I never paste AI-generated code directly into a feature branch without reading it line by line.

## Step 2: Write tests before I write implementation

I find AI strongest when it writes tests against code I have already written. I paste a 100-line service function into the chat and ask:

> "Write five pytest cases for this function. Cover the happy path, a missing required field, a duplicate database entry, a timeout, and an unexpected exception."

This takes under two minutes. I review the assertions, add any edge cases the AI missed, and run the suite. If the tests pass, I know the function behaves as intended before I refine the implementation.

## Step 3: Explain legacy code in plain English

When I inherit a module with no documentation, I copy a single function into the chat and ask for a plain-language summary:

> "Explain what this function does, what it returns, and what side effects it has."

The AI usually identifies the input, output, and side effects correctly. I treat its explanation as a hypothesis, not documentation. I verify by tracing one execution path through the debugger.

## Step 4: Automate the boring queries

For SQL, I ask the AI to convert a natural-language requirement into a query:

> "Write a PostgreSQL query that returns the top ten customers by total spend in the last six months, excluding cancelled orders."

I run the query against a staging database first, check the execution plan, and only then promote it to production. I keep a text file of prompts that worked well so I can reuse them for similar tables.

## Numbers that matter

In practice, this workflow saves me roughly 20 to 40 minutes per feature on boilerplate and tests. A standard CRUD endpoint that used to take an hour now takes twenty minutes, including review. The time I reclaim goes toward debugging integration issues and writing documentation.

## The honest limitation

AI writes plausible code, not correct code. It invents library functions, confuses argument order, and misses security context. I treat every suggestion as untrusted input. The trade-off is speed versus vigilance: I move faster, but I must spend more time reviewing than I would if I wrote every line myself. If I skip the review step, I ship bugs faster.

## How I start

If you want to adopt
