# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend afternoons writing the same boilerplate: database models, API route handlers, form validation schemas, and unit tests that checked the obvious cases. The work was necessary, but it left little energy for the parts of the job that actually require deep thinking—architecture, edge cases, and performance.

About a year into using AI coding tools daily, my output changed. I now write roughly 30 to 40 percent of new feature code with AI assistance, and I ship small features in hours instead of days. The gain is real, but it comes with a specific trade-off I will get to later.

Here is the setup and workflow that works for me.

## The tools I actually use

I do not switch tools constantly. I use three, and I know their limits.

- **GitHub Copilot** inside VS Code for inline autocomplete. I trigger it by writing a comment that describes intent, then I accept, reject, or rewrite the suggestion.
- **Cursor** for multi-file refactoring. It reads the surrounding files in my project and can apply changes across components, services, and tests in one pass.
- **Claude** or **ChatGPT** in a browser window for architecture questions, writing test cases, and explaining error traces I do not immediately understand.

I do not paste production secrets, API keys, or customer data into any of them.

## A concrete workflow: building a CRUD endpoint

When I need to create a new resource endpoint, I follow these steps every time.

**Step 1: Define the contract first.**  
I write the TypeScript interface or database schema manually. AI is good at implementation, but I want to own the data shape.

**Step 2: Scaffold with Copilot.**  
Inside the route file, I write a comment like:

```ts
// POST /invoices - validate body, save to database, return created invoice with ID
```

Copilot suggests the handler, the validation middleware, and the database call. I rarely accept the whole block. I accept the shape and rewrite the error handling to match my project's standards.

**Step 3: Generate tests with a chat tool.**  
I paste the handler into Claude and ask it to generate Jest tests for the happy path, a missing required field, and a database timeout. I get back a test file, then I run it locally.

**Step 4: Review the diff like a pull request.**  
I open the git diff and read every line. If I cannot explain what a line does, I delete it and write it myself.

Using this flow, I cut the time to build a standard CRUD controller from roughly 40 minutes to about 8 minutes. The saved time goes into writing integration tests and reading the library documentation I would otherwise skip.

## A real refactoring example

I inherited a 220-line function that validated invoices across three currencies, calculated tax, and formatted the output. It was one nested conditional after another.

I pasted the function into Cursor and asked it to split the logic into pure functions with type guards. It returned four smaller functions and a main orchestrator. The AI version was shorter, but it had a bug: it assumed tax rates were always two decimal places. My jurisdiction uses four in some cases.

I spent 15 minutes fixing the edge case and adding tests for it. That was still faster than rewriting the whole function by hand, which would have taken an hour. The key was that I treated the AI output as a first draft from a junior developer, not a finished product.

## The honest limitation

AI writes code that looks correct but fails at integration points. I once accepted a suggestion that called a library method which had been deprecated two major versions ago. The code compiled, the tests passed locally, and it
