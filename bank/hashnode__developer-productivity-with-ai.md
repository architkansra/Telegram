# Developer productivity with AI

# My AI-Augmented Developer Workflow

I spent an entire afternoon manually writing the same CRUD boilerplate for three different endpoints. The next week, I fed the database schema to an AI assistant and had the first draft in under ten minutes. That shift changed how I ship code, but it did not remove the need to read every line.

## The tools I keep open

I use three tools in a regular rotation. The first is an AI-powered code editor—Cursor or VS Code with GitHub Copilot—for inline completions while I type. The second is a general-purpose chat model, usually Claude or ChatGPT, for architecture questions, regex generation, and writing test cases. The third is my terminal, where I run the code the AI suggests. I never merge AI-generated code without executing it first.

## My daily loop

When I start a feature, I do not open the editor immediately. I write a plain-language spec and paste it into the chat window.

Example prompt: "Create a Go handler that validates a JWT, fetches a user from PostgreSQL, and returns a 404 if the user is missing. Return the interface before the implementation."

Once I have an interface I agree with, I ask for the implementation. I accept the inline suggestion, then immediately rename variables and functions to match my codebase conventions. AI models tend to use generic names like `data`, `resp`, or `handleRequest`, which make code reviews harder later.

Next, I write tests. I prompt: "Write table-driven tests for this handler covering a valid token, an expired token, and a missing authorization header." I paste the generated test file into my project, run the suite, and fix failures. When a test fails, I copy the exact error message back to the chat and ask for a correction. I repeat this until the tests pass.

Finally, I ask the AI to suggest edge cases I might have missed. It often catches things like nil pointer dereferences or unhandled database errors that I would have overlooked during a manual review.

## A concrete example

Last month I needed to refactor a 200-line JavaScript function that transformed API responses. Doing it by hand would have taken me about four hours, including manual testing. I pasted the function into the chat and asked for a type-safe TypeScript rewrite with unit tests. The AI produced a first draft in roughly eight minutes. I spent another thirty minutes adjusting the types, fixing two incorrect assumptions about the API response shape, and running the test suite. Total time: under one hour. The code has been in production for weeks without a bug report related to that module.

## The honest limitation

AI writes code that looks correct but behaves wrong. It will confidently call an API method that does not exist, import a package that is not installed, or handle an error by swallowing it silently. Because the output reads like working code, it is easy to skim during review and miss a subtle bug. I now treat every AI suggestion as untrusted third-party code: I read it, I run it, and I test it before it gets committed.

## Rules I follow

- Never paste secrets, API keys, or customer data into a chat window.
- Always run the linter and test suite on AI-generated code.
- If I cannot explain how a function works, I do not merge it.
- Use AI for boilerplate and test generation, not for architectural decisions.

AI has made me faster at writing code, but it has not made me faster at understanding it. The bottleneck is still review, debugging, and maintenance—and that is exactly where my attention belongs.
