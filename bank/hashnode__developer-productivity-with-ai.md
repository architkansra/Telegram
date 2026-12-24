# Developer productivity with AI

# How I Ship Code Faster With AI Coding Assistants

I used to spend my mornings writing the same boilerplate: controller methods, repository interfaces, and the accompanying unit tests that check happy paths and nothing else. It was honest work, but it was slow. I now use AI coding assistants to handle the repetitive parts so I can spend more time on architecture and edge cases. Here is the workflow I actually run.

## The tools I use

- **GitHub Copilot** for inline autocomplete inside my IDE. It suggests the next line, the next block, and sometimes the whole function as I type.
- **Cursor** for multi-file refactoring. I can highlight a folder, describe the change I want, and watch it apply edits across ten files at once.
- **Claude** for architecture discussions and writing complex test cases. I paste a module and ask it to find missing edge cases or suggest a better interface.

I pay for all three because they solve different problems. Copilot is for speed while typing. Cursor is for structural changes. Claude is for thinking through design before I write code.

## My daily setup

Before I start a feature, I drop a short context file into the repository root. I call it `AI_CONTEXT.md`, and it contains:

- The tech stack and versions
- Naming conventions for components and utilities
- Where tests live and what naming pattern they follow
- A link to the database schema or API contract I am implementing

When I open a chat with the assistant, I paste that context first. Without it, the suggestions are generic. With it, the code matches the project style enough that I spend less time reformatting.

## Step 1: Generate the boring parts

When I need a new API endpoint, I describe it in one paragraph to Copilot:

> Create a POST /invoices endpoint. Validate that the customer ID exists, calculate line-item totals, apply a 10 percent discount if the coupon code is valid, and return the invoice ID. Use the existing repository pattern.

The assistant generates the controller, the service method, and the repository call. I review it, adjust the validation logic, and move on. What used to take me about 40 minutes now takes roughly 12 minutes, including review.

## Step 2: Write tests I would otherwise skip

I write the implementation first, then ask the assistant to generate tests for edge cases:

- Empty input arrays
- Null foreign keys
- Concurrent updates to the same record
- Rate-limit headers from an external API

It catches three or four scenarios I would have forgotten. My test coverage on new modules usually lands between 80 and 90 percent without me manually writing every case.

## Step 3: Refactor legacy functions

I take a 200-line function that handles report generation, highlight it in Cursor, and ask:

> Split this into three functions with clear responsibilities. Add TypeScript types. Keep the public API unchanged.

It produces the refactor in seconds. I run the existing test suite to verify nothing broke, then clean up variable names. A refactor that used to consume an afternoon now takes about 25 minutes.

## Step 4: Understand unfamiliar code

When I inherit a module I did not write, I paste 50 to 100 lines into Claude and ask for a plain-language summary of what it does, what it imports, and where it might fail. This saves me from opening five other files just to trace a single data flow.

## The numbers

Across a typical two-week sprint, I estimate I save six to eight hours on boilerplate, test scaffolding, and mechanical refactoring. That time goes into reviewing pull requests, optimizing database queries, and talking with product about requirements.

## The honest limitation

AI assistants are confident about wrong code. They will invent method names, import packages
