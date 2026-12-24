# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Things

I once spent an afternoon writing the same CRUD boilerplate for three different API endpoints. The pattern never changed: validate input, query the database, map the result to a DTO, return a JSON response. By the third endpoint I was copy-pasting and renaming variables, which is exactly when mistakes happen.

Now I start by writing a comment that describes what the function should do, then let the autocomplete suggest the implementation. I use GitHub Copilot in VS Code for public repositories, and for private code I run a local model through Ollama connected to Continue.dev so nothing leaves my machine. The setup took about twenty minutes to configure, and I have been using it daily ever since.

Here is the workflow that actually works for me.

## 1. Write the intent, not the syntax

Instead of typing `async function fetchUser(id)` and filling in the body by hand, I write:

```ts
// Fetch a user by ID from the database. Throw NotFoundError if missing.
```

The AI usually suggests the full function body, including the try/catch block and the error class instantiation. I accept roughly 40 percent of inline suggestions. The rest I reject because they import a library I do not use or catch errors too broadly.

## 2. Generate tests first, then the implementation

For a payment reducer I was maintaining, I asked the AI to write Jest tests for every edge case: missing amount, negative amount, currency mismatch, and concurrent updates. It produced about sixty lines of test code in under a minute. I ran them, they failed because the reducer did not exist yet, then I asked the AI to implement the reducer until the tests passed.

Writing the tests manually would have taken me about two hours. With the AI generating the cases and me verifying the assertions, the whole cycle took twenty minutes. The catch is that I still read every test assertion. If I do not understand why a test expects a specific value, I do not merge it.

## 3. Refactor with a specific target

I do not ask the AI to "make this code better." That produces vague, generic changes. Instead I give it a narrow instruction:

> Extract the validation logic from `processCheckout` into a pure function called `validateLineItems`. It should return an array of error strings.

The AI returned three functions and one type error. I fixed the type error, ran the linter, and confirmed the behavior matched the original function by running the existing test suite. The refactor removed about eighty lines from a single file, but I only committed it after the full CI pipeline passed.

## 4. Debug by pasting the stack trace, not the whole file

When a production error shows up in Sentry, I copy the stack trace and the relevant error message into the chat window. I ask: "What is the most likely cause of this null pointer exception in this middleware?" The AI often points to a missing null check or an unhandled promise rejection. I verify the hypothesis in the actual source code before applying any fix.

Pasting an entire source file usually confuses the model and gives me hallucinated line numbers. A stack trace plus ten lines of context works better.

## 5. Let it write commit messages and documentation

After a feature branch is complete, I run `git diff` and paste it into the chat with this prompt:

> Write a conventional commit message and a three-sentence summary of changes for this diff.

It drafts the message, and I edit the tone to match my team's style. For documentation, I ask it to document a function's parameters and return value based on the implementation. I always check the docs against the actual code because AI occasionally documents parameters that were renamed during refactoring.

## The honest limitation

AI writes code that looks correct but sometimes calls methods that
