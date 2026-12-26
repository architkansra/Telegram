# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend entire mornings staring at a blank test file, trying to remember the exact mock setup for a payment gateway we built months ago. Now I open the editor, paste the existing service file into the chat window, and ask for test cases that match our current patterns. The first draft is rarely perfect, but it is never blank.

Here is the workflow I have settled on, and where it still breaks down.

## The Setup

I run an AI pair programmer inside my editor. It does not replace my IDE; it lives beside it. I keep three windows open during a session: the source file I am editing, the test file I am writing, and the AI chat pane where I paste context.

I do not ask the AI to "build a feature." That prompt is too vague and produces code that compiles but does not fit the repository. Instead, I feed it constraints: the framework version, the naming convention, the error-handling standard, and the location of similar examples in the codebase.

## The Workflow

Step one: gather context. I copy the interface I am implementing, the nearest sibling component, and the relevant test file into the chat. Without this, the AI guesses at import paths and invents helper functions that do not exist.

Step two: define the contract. Before asking for implementation, I describe the inputs, outputs, and edge cases in plain language. I write this as if I were handing the task to a junior developer who has never seen the project.

Step three: generate in small units. I ask for one function at a time, not an entire module. A single function is easier to verify, easier to reject, and easier to integrate. If the AI returns fifty lines, I ask it to split the response into three smaller pieces.

Step four: verify immediately. I paste the suggestion into a scratch file, run the type checker, and execute the existing test suite. If the new code breaks a passing test, I discard it and rewrite the prompt with stricter constraints.

Step five: refactor manually. I never commit AI-generated code without reading it line by line. I rename variables to match our style, remove unused imports, and add comments where the logic is non-obvious.

## A Concrete Example

I recently needed to add input validation to a form that submits user preferences. The old approach took me about three hours: reading the validation library documentation, writing the schema, connecting it to the form state, and writing four test cases.

Using the workflow above, I spent twenty minutes prompting. The AI produced a validation schema and three test cases in one response. I spent another forty minutes adjusting error messages, adding a missing edge case for empty strings, and running the full test suite. Total time: one hour. The code passed review and has not required a hotfix.

## The Limitation

The AI writes code that looks correct but sometimes calls internal APIs that do not exist in our version of the library. It hallucinates method names with confidence. I have learned to treat every suggestion as a draft that requires integration testing, not as a finished pull request. The time I save on typing is partially re-spent on verification.

## What I Keep in Mind

AI is a force multiplier for existing skill, not a substitute for it. It accelerates boilerplate, test generation, and refactoring, but it does not understand the business logic unless I explain it. The developer who knows the system best still gets the best results.
