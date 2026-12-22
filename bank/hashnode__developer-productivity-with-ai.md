# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Things

I spent an entire afternoon writing the same CRUD boilerplate for three different API endpoints. The logic was identical: validate input, query the database, return a response, handle errors. By the third endpoint, I was copying, pasting, and renaming variables like a robot. That was the moment I stopped treating AI as a novelty and started treating it as a pair programmer.

Here is how I actually use AI in my daily workflow, the tools I rely on, the numbers I have seen, and the one trade-off I refuse to ignore.

## My Tool Stack

I use three tools depending on the task:

- **Cursor** (or VS Code with GitHub Copilot) for inline suggestions and multi-file refactoring.
- **Continue.dev** as an open-source alternative when I want to self-host the model or point it at a local endpoint.
- **Ollama** for running smaller models locally on code I cannot send to a cloud provider, such as proprietary authentication logic or financial algorithms.

I do not use one tool for everything. Cloud models are faster and better at context, but local models keep sensitive code off external servers.

## The Workflow I Follow

I never let AI write code in a vacuum. My process looks like this:

1. **Define the contract first.** I write the test, the type signature, or the API route skeleton before asking AI for anything. If I cannot describe what the code should do, I cannot verify what the AI produces.
2. **Prompt with constraints.** Instead of "write a login function," I write: "Generate a Python FastAPI route for user login. Use SQLAlchemy for the database query, Pydantic for request validation, and return a 401 with a generic message if credentials fail. Do not log passwords."
3. **Paste and compile.** I accept the suggestion, run the linter, and execute the test suite. AI code often looks correct but fails on import paths or naming conventions specific to my project.
4. **Refactor to match the codebase.** I rename variables, adjust indentation, and remove comments the AI added that explain obvious logic.
5. **Explain every line before committing.** If I cannot explain what a block of code does, I delete it and write it myself.

## Concrete Example

I recently needed to build a bulk-import endpoint for CSV files. The requirements were:

- Parse the CSV stream without loading the whole file into memory.
- Validate each row against a schema.
- Insert valid rows in batches of 500.
- Log skipped rows with error reasons.

I prompted the AI with those exact constraints and asked for a Go implementation. It returned a complete handler using `encoding/csv`, `database/sql`, and a transaction wrapper. The generated code handled the streaming and batching correctly, but it hardcoded the batch size and used `log.Printf` instead of my project's structured logger. I fixed those two issues in about five minutes.

Writing that same handler from scratch would have taken me roughly 40 minutes. With AI generating the first draft and me reviewing it, the total time was 12 minutes.

## Numbers I Have Tracked

Over the last few months, I have kept rough notes on where AI helps and where it does not:

- **Boilerplate code:** Reduced from roughly 45 minutes to 8 minutes per standard endpoint.
- **Unit test generation:** AI writes the happy path in seconds. I still write all edge cases and failure modes myself.
- **Refactoring:** Extracting a 200-line function into four smaller functions takes about 10 minutes with AI suggestions, compared to 30 minutes manually.
- **Debugging obscure errors:** AI helps me understand stack traces faster, but I still verify the root cause in the source code rather than accepting the
