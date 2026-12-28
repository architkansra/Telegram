# Developer productivity with AI

# My AI-Assisted Developer Workflow

I keep three panes open on my screen: my editor, a terminal, and an AI chat window. The chat window is not there to write my code for me. It is there to remove the friction between an idea and a working implementation.

Here is how I use it, what I have measured, and where it falls short.

## 1. Boilerplate and scaffolding

When I start a new feature, I used to spend the first thirty minutes copying files, renaming components, and wiring up imports. Now I describe the structure I want and let the AI generate the skeleton.

Example: I needed a React form with client-side validation, a loading state, and an error boundary. Instead of writing the wrapper code by hand, I prompted the AI with the exact props and validation rules. It produced a component in about forty seconds. I then spent ten minutes cleaning up the naming and removing unused imports.

I track this loosely. A standard CRUD endpoint that used to take me forty minutes from empty file to first successful request now takes me roughly eight to twelve minutes. The time I save goes into thinking about edge cases instead of typing the same imports for the tenth time this week.

Tools I use for this: GitHub Copilot for inline completion inside the editor, and Cursor for multi-file edits where I need the AI to touch three files at once.

## 2. Decoding error messages

Stack traces are still the fastest way to waste an afternoon. When I hit an obscure error—say, a `ModuleNotFoundError` inside a Docker container or a CORS mismatch in a production build—I paste the full trace into the AI chat along with the relevant file paths.

I do not ask it to fix the code yet. I ask it to explain what the error means in the context of my stack. Once I understand the mechanism, I ask for two or three possible fixes and pick the one that matches my architecture.

This cut my average debugging time on unfamiliar errors from about two hours down to twenty minutes. The key is that I never copy-paste the suggested fix directly into production. I use it as a hypothesis, then verify it against the official documentation.

## 3. Writing tests I would otherwise skip

I am honest: I used to skip writing tests for utility functions because setting up the mocks felt tedious. Now I paste the function into the AI and ask it to generate five test cases, including one happy path and four edge cases.

For a date-formatting utility, it suggested cases for invalid timezones, leap years, null inputs, and strings that look like dates but are not. I reviewed them, adjusted two that did not match my business rules, and added them to my Jest suite.

The result is a test file I would not have written otherwise, and it caught a real bug during the next refactor when I changed how nulls were handled upstream.

## 4. Refactoring legacy code

I inherited a module with deeply nested callbacks and no type safety. I asked the AI to convert it to async/await and add TypeScript interfaces. It produced a first pass that was about 80 percent correct.

The remaining 20 percent required my attention: it missed one error handler, renamed a variable inconsistently, and left an unused import. I reviewed every change in the diff before accepting it. The refactor took me ninety minutes instead of the four hours I estimated doing it manually.

My rule for refactoring with AI is simple: if I cannot explain what a changed block does, I do not merge it.

## 5. Documentation and commit messages

Writing good commit messages takes mental energy I would rather spend on code. I feed the AI a summary of the changes—files touched, behavior changed, tests added—and ask it to draft a conventional commit message. I edit it for tone and accuracy, but it saves me from
