# Developer productivity with AI

# How I Ship Code Faster With AI Without Losing Control

I used to spend hours writing the same boilerplate: API clients, form validation schemas, and repetitive test files. Now I let AI draft the first version, and I spend my time reviewing and refining. My output has roughly doubled, but the real change is not speed—it is the shift from typing to thinking.

Here is my workflow.

## 1. Start with a spec, not a blank file

Before I open the editor, I write a short spec in plain language. I describe what the function should accept, what it should return, and what edge cases matter. I paste this into the AI chat window attached to my editor. The spec forces me to think through requirements before code exists, and it gives the model enough context to avoid hallucinating APIs that do not exist in my codebase.

Example spec:

```
Create a TypeScript function that validates a user registration payload.
Input: { email: string, password: string, confirmPassword: string }
Rules:
- email must match a standard email regex
- password must be at least 8 characters
- password and confirmPassword must match
Return: { valid: boolean, errors: Record<string, string> }
```

## 2. Generate the draft, then rewrite it

I use GitHub Copilot Chat inside VS Code. I highlight my spec and ask for an implementation. The first draft usually works, but it is rarely idiomatic. I look for three things:

- Does it use the libraries already in my project?
- Does it handle errors the way my team expects?
- Is it testable without mocking the entire world?

I rewrite the draft until it matches our style guide. That rewrite step is where the actual engineering happens. I treat AI output as a junior developer's pull request: functional, but always in need of senior review.

## 3. Let AI write the tests I would otherwise skip

I used to skip edge-case tests because writing them felt tedious. Now I ask the model to generate test cases for happy paths, invalid inputs, and boundary conditions. I paste them into Vitest or Jest, run them, and fix what fails.

A concrete example: I asked for tests around the validation function above. The model produced twenty cases, including empty strings, Unicode emails, and passwords with leading whitespace. Three of those cases exposed bugs in my first implementation that I had not considered. I kept the tests and fixed the code.

## 4. Use AI for refactoring, not just generation

When I inherit legacy code, I paste a function into the chat and ask for a refactor that improves readability without changing behavior. I compare the original and the refactored version side by side, run the existing test suite, and commit only when both pass. This has helped me reduce a 200-line data transformer to 45 lines in one afternoon.

## 5. Keep context tight

I do not paste entire codebases into the chat. I give the model the specific file, the relevant interface definitions, and the error message. Too much context creates noise; too little creates hallucinations. I aim for the smallest snippet that still makes the task unambiguous.

## The trade-off

The honest limitation is that AI-written code can look correct while containing subtle logic errors. Because the output reads like finished work, it is easy to approve without running it. I have shipped one off-by-one bug this way because I trusted the indentation and naming rather than the actual conditionals. Now I run every AI-generated block through the test suite before I consider it done.

AI handles the volume. I handle the correctness.
