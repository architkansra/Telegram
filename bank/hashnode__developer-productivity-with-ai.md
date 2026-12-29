# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I spent an afternoon refactoring a payment validation module and kept writing the same guard clauses over and over. I copied a pattern from another file, changed three variable names, and moved on. Ten minutes later I did it again. That repetition is where I started using AI not as a replacement for thinking, but as a faster way to type boilerplate I already understood.

Here is the workflow I have settled into, the tools I actually use, and where the approach breaks down.

## The tools in my daily loop

I run two setups depending on whether the codebase is proprietary or open.

**Cloud IDE assistant:** GitHub Copilot in VS Code. I use it for inline completions and for the chat panel when I need to refactor a block or write a test. I do not let it write entire files from scratch. I ask it to extend or modify code I have already selected.

**Local fallback:** Continue.dev connected to Ollama running a code-focused model on my machine. I use this when the repository contains authentication keys, customer data, or internal API contracts I cannot send to a cloud provider. The local model is slower and less accurate, but the code never leaves my laptop.

**Prompt habit:** I treat the AI like a pair programmer who has read the repository but does not know the business logic. Instead of saying "build a login page," I say "add a middleware function that checks for a valid JWT in the Authorization header and returns a 401 if it is missing or expired." Specific inputs get specific outputs.

## A repeatable workflow

When I start a feature, I follow this order:

1. **Write the interface first.** I define the function signatures, types, or API endpoints before asking the AI for implementation. This forces me to think about the contract before the code exists.
2. **Generate a failing test.** I ask the assistant to write a test for one of the signatures I just defined. I run it, watch it fail, then implement the minimum code to make it pass.
3. **Ask for edge cases.** Once the happy path works, I prompt for common failure modes: null inputs, network timeouts, invalid enum values, rate-limit responses.
4. **Review every suggestion line by line.** I never accept a multi-line completion without reading it. AI frequently imports a library that is not in `package.json` or calls a method that does not exist in the version we use.
5. **Run the full test suite and a type check.** If the AI changed more than one file, I check for drift in naming conventions and error handling.

## What the numbers look like

For routine CRUD endpoints, I estimate AI cuts the time from "blank file to passing tests" by roughly 40 to 50 percent. A standard user registration route with validation, hashing, and database insertion used to take me about 45 minutes including tests. With the workflow above, it takes 20 to 25 minutes.

For debugging, the savings are less predictable. Sometimes the assistant spots a null reference in three seconds. Sometimes it suggests three unrelated fixes and wastes 15 minutes. I count it as a net win only when I use it to narrow the search space, not to find the root cause for me.

## The honest limitation

AI is excellent at pattern matching and mediocre at architecture. It will happily suggest a perfectly written React component that duplicates logic already in a hook three directories away, because it does not know your folder conventions unless you paste them into the context window. If you accept its suggestions without checking existing code, you accumulate technical debt faster than you write features.

I treat AI as a typing accelerator and a second pair of eyes, not as a designer. The final decision on where code lives, how modules interact, and what belongs in a shared library remains
