# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I spent a morning staring at a 200-line Redux reducer that needed a new case for handling offline queue synchronization. I knew the pattern. I had written similar reducers before. But I still had to type out the action type, the immutable state update, and the loading and error flags by hand.

That is when I opened my editor's AI chat pane, pasted the existing reducer, and asked it to generate the new case following the same conventions. It returned the block in ten seconds. I adjusted two variable names, ran the type checker, and moved on. The whole task took eight minutes instead of forty.

Here is how I fit AI into my daily workflow, where it helps, and where it does not.

## Writing Boilerplate and Repetitive Code

I do not ask AI to architect systems. I ask it to write the glue code I would otherwise copy from an old project or a documentation page.

Examples I use regularly:

- Generating API client types from a Swagger/OpenAPI spec.
- Writing the repetitive parts of React form validation schemas.
- Converting a flat JSON response into TypeScript interfaces.
- Creating the standard setup and teardown for Jest test suites.

The step that matters is context. I paste three examples of existing code from my own repository before asking for the new block. Without that context, the AI guesses my naming conventions and folder structure. With it, the output usually matches my style well enough that I only need to rename a few identifiers.

## Debugging Stack Traces

When an error appears in production logs, I copy the full stack trace and the surrounding function into a chat window. I also paste the relevant environment details: Node version, dependency versions, and the exact input that triggered the failure.

The AI often suggests causes I did not consider, such as a race condition in an async effect or a missing null check after a library update. I treat those suggestions as hypotheses, not fixes. I verify each one against the actual code before changing anything.

One pattern that works well: ask the AI to explain the error as if I am a junior developer on the team. That forces it to avoid jargon and surface the actual control flow instead of just restating the error message.

## Learning Unfamiliar Codebases

Joining a new project means reading a lot of code I did not write. I use AI to summarize what a file does, but I always read the file myself first.

My prompt usually looks like this:

> Here is a service file from our payment module. Explain what this function does, what side effects it has, and what assumptions it makes about the database state.

The AI is good at surfacing implicit assumptions, such as "this function assumes the order already exists in the database." Those assumptions are often the source of bugs when I modify the code later.

## Writing Tests

I write the test cases myself, but I ask AI to generate the test data fixtures and mock objects. A realistic mock for a nested GraphQL response can take twenty minutes to build by hand. The AI produces it in seconds, and I spend two minutes pruning fields that are irrelevant to the test.

I also use it to generate edge cases: empty arrays, null values, expired tokens, and concurrent requests. Those are the cases I tend to forget when I am focused on the happy path.

## The Honest Limitation

AI writes code that looks correct but can reference APIs that do not exist, import functions from the wrong package, or introduce subtle security issues like hardcoded secrets or missing input validation. I have caught it suggesting a deprecated encryption method and inventing a method name on a standard library object.

Because of that, I never accept AI-generated code without running the test suite and a static analysis pass. If I do not understand every line it produced, I do not merge it.
