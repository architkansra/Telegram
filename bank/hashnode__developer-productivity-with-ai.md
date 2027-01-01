# Developer productivity with AI

# My AI-Augmented Development Workflow

I used to spend afternoons writing the same CRUD controllers, the same Dockerfiles, the same regex patterns for email validation. I still write them, but I no longer start from a blank file. Over the last year, I have folded AI into my daily loop as a pair programmer that never gets tired of repetition. It has not replaced my judgment, but it has changed where I spend my energy.

Here is the system I use, the tools that earned a permanent place in my setup, and the one trade-off I have learned to manage.

## 1. I let AI write the boilerplate, I write the boundaries

My IDE has inline completion enabled. When I start a new service, I type the first line of a route handler or a database migration and let the model suggest the rest. For a standard Express route with input validation and error handling, the suggestion usually covers 80 percent of the structure. I accept it, then I rewrite the parts that touch business logic, authentication, and database transactions.

The concrete time difference is stark. Scaffolding a new REST endpoint with validation, a model, and a route file used to take me about forty minutes. With inline suggestions, I get to a compilable draft in five minutes. The remaining thirty-five minutes go into edge cases, unit tests, and deciding where the logic actually belongs.

Tools I use for this:
- GitHub Copilot for inline completion inside VS Code and JetBrains IDEs.
- Cursor for multi-file edits when I need the model to understand context across three or four files at once.

## 2. I paste legacy code into the chat and ask for a summary, not a rewrite

Joining a project with undocumented code used to mean two days of reading, tracing variables by hand, and asking teammates questions that interrupted their flow. Now I copy a suspicious function into the IDE chat panel and ask: "What does this do, and what are the failure modes?"

The model often returns a plain-English summary that catches the obvious bugs: a missing null check, an off-by-one loop, a SQL query that ignores the index. I verify the summary against the actual code, then write a test that locks in the current behavior before I refactor anything.

This cut my onboarding time on a legacy codebase from two days to roughly four hours. The key is that I never ask the model to rewrite legacy code on the first pass. I ask it to explain. Rewriting comes after I understand the invariants.

## 3. I use AI as a rubber duck for debugging

When I hit a stack trace I do not recognize, I paste the error and the surrounding twenty lines into the chat. I ask for three possible causes, ranked by likelihood. The model is wrong more often than it is right, but it is wrong in useful directions. It reminds me to check the environment variable I forgot, the nullable column I assumed was required, or the race condition I ignored.

For example, I recently debugged a timeout in a background job. The model suggested checking the database connection pool size. It turned out the real issue was a missing index, but the suggestion forced me to look at the connection layer, where I found the pool was exhausting itself because of the missing index. The model pointed me to the right neighborhood, even if it did not identify the exact house.

I keep a scratchpad open while debugging. Every time the model suggests a fix, I write it down as a hypothesis and test it before I apply it. I do not paste API keys, customer data, or internal credentials into the chat window.

## 4. I generate documentation after the code is stable

I write the code and tests first. Once a feature is merged, I ask the model to draft a README section or an API doc based on the diff. It produces a first draft in seconds.
