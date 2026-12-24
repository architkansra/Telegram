# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend entire mornings writing the same boilerplate: API route handlers, form validation schemas, and repetitive test cases. The code was simple, but it swallowed hours that I needed for harder problems. I started integrating AI into my editor, and the shift changed how I ship features.

Here is the workflow I use, the tools I rely on, and the one trade-off I watch closely.

## 1. I start with a spec, not a blank prompt

Before I open the chat panel, I write a short comment block or paste an OpenAPI snippet describing exactly what the function needs to do. I include the input shape, the output shape, and one error case.

Example:

```ts
// POST /users
// Body: { email: string, password: string }
// Returns: { id: string, created_at: string }
// Error: 409 if email already exists
```

I feed that into GitHub Copilot Chat in VS Code and ask it to generate the route handler. Because the boundaries are defined, the AI spends less time guessing and more time writing code that fits the existing patterns in my repository.

## 2. I use inline edits for refactoring, not just generation

When I have a working but messy function, I select the block and ask the AI to:

- Add error handling and structured logging
- Convert callbacks to async/await
- Extract a repeated block into a utility function
- Add TypeScript types to a JavaScript file

I use Cursor for multi-file refactors because it can track changes across related files. For a single file, Copilot’s inline edit is faster. I review every suggestion line by line before accepting.

## 3. I let AI write the tests I would otherwise skip

I used to skip edge-case tests because they felt tedious. Now I prompt the AI to generate Jest or Pytest cases for:

- Empty input
- Null values
- Maximum string length
- Invalid types
- Concurrent requests

I still write the happy-path tests myself, but having the AI draft the edge cases means my test coverage goes up without adding an hour to my day.

## 4. I run local models when code cannot leave the machine

For proprietary codebases, I use Ollama with a local code model so nothing is sent to a cloud API. The local model is slower and less accurate than the cloud alternatives, but it keeps sensitive logic on my machine. I use it for internal API design and database schema reviews.

## The numbers I actually see

A standard CRUD endpoint that used to take me 45 minutes now takes about 12 minutes, including review. I estimate that AI handles roughly 60 percent of my boilerplate tokens. The time I save goes into architecture decisions and performance tuning instead of typing.

## One honest limitation

The code looks correct, but it can import outdated dependencies or hallucinate a library function that does not exist. I now spend more time reviewing imports and security boundaries than I used to, which means I type less but think harder about every line the AI suggests. I never merge AI-generated code without running the test suite and checking the package versions manually.

If you adopt this workflow, treat the AI as a fast junior developer who needs a senior engineer to review the pull request. The speed gain is real, but the review responsibility stays with you.
