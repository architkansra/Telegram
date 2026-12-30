# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to write every unit test by hand. Now I write the first failing test, describe the behavior in plain English, and let an AI suggest the implementation. I still review every line, but the blank page problem is gone.

Here is how I fit AI into my daily development work, the tools I reach for, and where I draw the line.

## The workflow I follow

I do not let AI write features autonomously. I use it as a pair programmer that types fast but has no context about my production database schema or my company's error-handling conventions.

My repeatable process looks like this:

1. **Define the contract first.** I write the function signature, the interface, or the API endpoint route before I ask AI for anything. If I cannot describe the input and output, I do not generate code yet.
2. **Write one failing test.** I write a test that captures the expected behavior. It fails because the implementation does not exist yet.
3. **Prompt with context.** I paste the surrounding file, the test, and a one-sentence description of what the function should do. I explicitly tell the AI not to refactor unrelated code and to match the existing style.
4. **Generate and run.** I accept the suggestion, run the test suite, and fix compilation errors.
5. **Manual refactor.** I read the AI-generated code line by line. I rename variables to match my domain language, remove unused imports, and extract methods that are too long.
6. **Explain it aloud.** If I cannot explain what a block of code does to a rubber duck, I delete it and write it myself.

## Where it saves the most time

**Boilerplate and data shapes.** Creating request/response DTOs, validation schemas, and repetitive CRUD controllers used to take me an afternoon. Now I generate a first draft in minutes and spend the rest of the time on edge cases.

**Test scaffolding.** AI is good at writing the happy-path test and a few obvious failure cases. I still add the weird production bugs I remember from past incidents, but I no longer start from an empty test file.

**Refactoring legacy blocks.** I select a 150-line function, ask the AI to split it into smaller pure functions with clear names, and then I verify the behavior against the existing tests.

**Documentation.** I paste a complex function and ask for a README-style explanation. I edit it heavily, but it gives me a starting point instead of staring at a blank markdown file.

## Tools and setup

I use an IDE with inline autocomplete (for example, GitHub Copilot or Cursor) for small suggestions as I type. For larger tasks, I paste code into a chat-based AI (such as Claude or ChatGPT) and iterate in a separate window. I keep a personal prompt library with templates for:

- "Write unit tests for this function using Jest"
- "Refactor this method to reduce cyclomatic complexity"
- "Explain this SQL query and suggest indexes"

The specific tools matter less than having a consistent place to generate code and a consistent place to review it.

## Honest limitation

AI writes code that looks correct but can fail silently. It might suggest a library function that does not exist in your version, or handle a null case incorrectly in a way that compiles fine. I treat every AI suggestion as untrusted code until it passes my test suite and I can explain it. If I am debugging a production incident at 2 a.m., I turn the autocomplete off and write the fix myself. Speed is not worth a regression I do not understand.

## The rule I keep

AI accelerates typing, not thinking. I use it to remove the mechanical work of starting files and writing tests, but I never let it make architectural decisions. If a feature touches payments
