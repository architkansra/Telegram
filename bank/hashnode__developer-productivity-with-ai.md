# Developer productivity with AI

# AI in My Daily Developer Workflow

I keep three panes open when I code: my editor, a terminal, and an AI chat window. That setup has been my default for a long time, though I will not claim it works for everyone.

Here is the actual workflow.

## 1. Boilerplate and repetition

When I start a new React component or a Python data class, I write the first ten lines by hand—imports, type hints, the basic structure. Then I let GitHub Copilot autocomplete the rest. I accept roughly four out of ten suggestions. The ones I keep usually save me from typing repetitive prop types or SQLAlchemy field definitions. I estimate this cuts the time I spend on scaffold code by about half.

## 2. Explaining unfamiliar code

I inherit a lot of legacy code. When I open a 200-line function I did not write, I paste it into Claude and ask for a plain-language summary plus a list of side effects. I do not paste secrets or customer data. The summary is usually correct about the happy path, but it often misses edge cases buried in conditional logic, so I treat it as a map, not the territory.

## 3. Writing tests

For a pure function, I ask the AI to generate five to ten test cases covering normal input, null input, and extreme values. I copy the output into my test file, then delete anything I cannot verify by hand. The AI tends to forget import paths in my specific project structure, so I spend as much time fixing its imports as I would writing the tests from scratch. The value is in the edge cases I would not have thought of on my own.

## 4. Debugging

When I hit a stack trace I do not recognize, I paste the trace and the surrounding fifty lines into the chat window and ask for three likely causes. The AI usually identifies one correct issue and two red herrings. I use the correct one to narrow my search, then I verify the fix with a regression test before merging.

## 5. Refactoring

I use Cursor’s inline edit feature to extract methods or rename variables across a file. It handles mechanical renames well, but it sometimes renames a variable in a comment or string literal where it does not belong. I run the project’s test suite after every AI-assisted refactor.

## The honest limitation

AI writes code that looks correct but behaves subtly wrong. I spend more time reviewing AI-generated code than I used to spend writing the same code myself. If I am not willing to read every line and run the tests, I do not use the tool.

## What I do not use it for

I do not ask it to design system architecture, choose dependencies, or write authentication logic from scratch. Those decisions require context about my database schema, team constraints, and threat model that a chat window does not have.

If you want to try this, start small: turn on autocomplete in your editor, accept only the suggestions you fully understand, and never commit AI-written code without running your test suite first. The productivity gain comes from removing tedious typing, not from outsourcing your judgment.
