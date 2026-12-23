# Developer productivity with AI

# My AI-Augmented Developer Workflow

I used to spend the first hour of most coding days writing the same boilerplate: database models, API route handlers, and unit test stubs. Then I started treating AI as a pair programmer rather than a search engine. The change did not happen overnight, and it did not remove the need to think. It changed what I spend my thinking time on.

## Tools I keep in rotation

I use three tools consistently, regardless of the project or language.

- **GitHub Copilot** for inline autocompletion while I type.
- **Cursor** (or VS Code with a chat extension) for multi-file refactoring and explaining legacy code.
- **A general LLM** (Claude or ChatGPT) for architecture questions and writing test scenarios from plain English.

I do not switch tools based on what is trending. I switch based on whether the task is writing code, reading code, or deciding what code to write.

## Step 1: Generate scaffolding, not final code

When I start a new feature, I prompt for the skeleton first. For a REST endpoint in Node.js, I might ask:

```
Create an Express route handler for POST /orders. 
Include input validation with Zod, a Prisma database call, 
and standardized error responses. Do not implement business logic yet.
```

The AI returns a file with imports, route definitions, and placeholder functions. I review every line, fill in the actual business rules, and delete anything I do not need. This cuts the time from blank file to compilable draft from roughly 40 minutes to about 8 minutes. The saved time goes into edge-case thinking instead of typing imports.

## Step 2: Debug by pasting errors, not guessing

When a function throws an exception I do not immediately recognize, I copy the error message, the relevant function, and the input that caused the failure into the chat tool. I ask it to list the three most likely causes and suggest a fix.

I never paste the entire codebase. I paste 30 to 60 lines around the error. This keeps the context tight and prevents the AI from hallucinating dependencies that do not exist. I apply the fix manually, run the test suite, and only then commit.

## Step 3: Write tests after the implementation

I write the feature first, then use AI to generate test cases. I provide the implementation and ask for tests covering:

- The happy path
- Missing required fields
- Invalid data types
- Boundary values (zero, negative numbers, empty strings)
- Concurrency or race conditions if applicable

For a typical payment processing function, the AI might produce 12 to 15 test cases. I keep the ones that make sense, rewrite the ones with awkward assertions, and discard the duplicates. This usually gets me to 80 to 90 percent coverage without writing every test from scratch.

## Step 4: Refactor with file context

When I need to clean up a module, I open the file in Cursor, highlight the function, and ask:

```
Extract this function into smaller, single-responsibility pieces. 
Keep the public API unchanged. Add JSDoc comments.
```

I review the diff carefully. AI refactoring sometimes inlines constants that were intentionally exported, or renames variables in a way that breaks external imports. I run the linter and the full test suite before accepting the changes.

## The honest limitation

AI writes code that looks correct but can fail under load or with unusual data. It tends to produce average solutions—readable, conventional, and sometimes inefficient for high-traffic paths. I treat AI output as a draft that requires the same review I would give a junior developer's pull request. If I skip that review, I trade short-term speed for long-term technical debt.

## What stays human
