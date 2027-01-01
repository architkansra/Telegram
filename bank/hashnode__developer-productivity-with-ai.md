# Developer productivity with AI

# AI in My Daily Developer Workflow

I used to spend afternoons writing the same controller boilerplate, decoding cryptic stack traces, and writing unit tests for edge cases I could not think of at 2 PM. Now I use AI as a pair programmer that never gets tired, but I still treat every suggestion as unverified code until I run it.

Here is the system I use, the tools I reach for, and where it falls short.

## 1. Boilerplate generation with inline chat

When I start a new feature, I open my IDE's inline chat and paste a comment describing the endpoint I need.

Example:

```ts
// Create a POST /invoices endpoint that accepts JSON,
// validates the amount is positive, saves to Postgres,
// and returns a 201 with the new invoice ID.
```

The AI generates the route handler, validation middleware, and database query. I accept the block, then change three things: the table name, the error message format, and the authentication guard.

A task that used to take 40 minutes now takes 8 minutes. The time I save goes into testing the happy path and the failure path instead of typing imports.

## 2. Debugging stack traces without context switching

When an exception hits production, I copy the full stack trace and the surrounding log lines into a chat window. I ask two questions:

- What is the most likely cause of this error?
- Show me three ways to reproduce it locally.

The AI usually identifies the null pointer, the missing environment variable, or the race condition faster than I can grep through logs. I still verify the fix in a staging environment before deploying, but the mean time to diagnosis drops from hours to minutes.

## 3. Writing tests I would otherwise skip

I write the implementation first, then feed the function to the AI and ask for test cases covering:

- Valid input
- Invalid input
- Empty input
- Concurrent calls
- Timeout behavior

For a payment processing function, the AI suggested 14 test cases. I kept 11, discarded 2 that mocked internal implementation details, and wrote 3 more that the AI missed. My test coverage for that module went from 0% to 94% in about 15 minutes.

## 4. Explaining legacy code I did not write

Inheriting an old codebase is slower than writing new code. I select a 200-line file, open the chat sidebar, and ask:

- What does this function do in plain English?
- What are the side effects?
- Which lines are dead code?

The AI gives me a summary I can paste into a TODO comment or a pull request description. This prevents me from deleting a line that looks useless but handles a specific edge case from three years ago.

## 5. Drafting documentation and commit messages

After a feature is merged, I ask the AI to write the README section based on the diff. I also use it to draft commit messages that follow our team's convention:

```
feat(invoices): add idempotency key support

- Generate idempotency key from request header
- Return 409 on duplicate key within 24 hours
- Add unit tests for key collision
```

I edit the message before committing, but the draft saves me from staring at a blank editor.

## My honest limitation

AI writes plausible code that compiles and passes basic checks, but it does not understand your production data. It will suggest an API endpoint that exists in the documentation but not in your version, or a database query that works on a small table and locks under real load. I treat every AI suggestion as a first draft that requires code review, tests, and deployment verification. If you stop reading the output, you will ship subtle bugs faster than ever before.

## The workflow I repeat

1. Write a one-sentence comment describing
