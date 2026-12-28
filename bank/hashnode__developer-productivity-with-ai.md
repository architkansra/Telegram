# Developer productivity with AI

# AI in My Daily Coding Workflow

I started using AI coding assistants because I was tired of writing the same boilerplate for every new API endpoint. I did not want to replace my judgment; I wanted to stop typing the same imports, error handlers, and test scaffolding ten times a day.

## The tools I actually use

I run three tools, each with a fixed role.

- **GitHub Copilot** inside VS Code for inline completions while I write a function.
- **Cursor** for refactoring across multiple files and for asking questions about a codebase I did not write.
- **Ollama** with the **Continue** extension when I need to keep sensitive code on my own machine instead of sending it to a cloud API.

I do not bounce between them constantly. Copilot handles the typing. Cursor handles the architecture. Ollama handles the private stuff.

## A concrete workflow

Here is how I build a new REST endpoint today.

**Step 1: Scaffolding.** I write a comment describing the route, the expected payload, and the error cases. Copilot suggests the route handler, the validation middleware, and the response shape. I accept about one in four suggestions verbatim. The rest I edit or reject.

**Step 2: Data access.** I paste the schema into Cursor and ask it to generate the repository layer. It usually produces the query and the mapping logic in under a minute. I check the SQL against our migration files before I run anything.

**Step 3: Tests.** I ask the assistant to write unit tests for the happy path and two failure paths. It generates a test file with mocked dependencies. I run the suite, fix the mocks that do not match our actual service interfaces, and add edge cases the assistant missed.

**Step 4: Documentation.** I highlight the finished handler and ask for a one-paragraph summary plus an example curl command. I paste that into the README and move on.

## What changed in practice

Before I used these tools, a standard CRUD endpoint with tests took me roughly 90 minutes. Now the same work takes about 35 to 45 minutes. The time savings come mostly from not typing imports, not hunting down the exact argument order for a library function, and not writing the first draft of repetitive test cases.

I accept roughly 25 percent of inline completions. The rest are wrong, outdated, or stylistically off. I treat every suggestion as a draft written by a junior developer who knows the syntax but not the business rules.

## The honest trade-off

I spend more time reading code than writing it, and that creates a blind spot. AI-generated code often looks correct at a glance, which means I have caught myself approving a subtle logic error because the indentation and variable names looked familiar. I now force myself to step through at least one critical path in the debugger before I merge anything AI-assisted.

## Where I draw the line

I do not use AI for security-critical code, for proprietary algorithms, or for anything I cannot explain in a code review. If I cannot trace where a piece of logic came from, I rewrite it myself. The assistant writes the draft; I am still responsible for the merge.
