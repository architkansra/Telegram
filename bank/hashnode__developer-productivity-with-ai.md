# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I write most of my production code in an editor with an AI pair programmer running in the sidebar. It does not replace my judgment, but it removes the tedious parts of shipping features. Over the last year, I have folded AI into four specific parts of my workflow: scaffolding, debugging, explaining legacy code, and refactoring.

## 1. Scaffolding with inline completion

I use GitHub Copilot for boilerplate. When I start a new function, I write a comment describing what it should do, then let the tool suggest the implementation.

Example comment in a TypeScript service:

```typescript
// Validate an incoming webhook payload, return a typed object, 
// and throw a descriptive error if the signature is missing
```

The model usually generates the function body, the type definitions, and the error handling in one block. I then:

1. Rename variables to match my domain language.
2. Delete any imports I do not actually use.
3. Write one test case for the happy path and one for the error path.
4. Run the test suite before accepting the code.

A standard REST endpoint with validation and error handling used to take me about twenty-five minutes to write by hand. With this loop, I get to a reviewable draft in under five minutes. The time I save goes into testing edge cases instead of typing the same `try/catch` block for the tenth time.

## 2. Debugging stack traces

When an exception stops a service, I copy the full stack trace and the three files involved into a chat window with Claude. I ask it to list the most likely causes and the exact line where the state probably became invalid.

A `NullPointerException` in a Java service that took me two hours to trace manually took me twenty minutes once I pasted the trace and the relevant source files into the chat. The model spotted that a configuration object was being initialized after the service that depended on it, which was not obvious from reading the code linearly.

Rule: I never paste API keys, database credentials, or customer PII into the chat. If the stack trace contains secrets, I sanitize it first or I do not use the tool for that incident.

## 3. Explaining legacy code

I inherited a four-hundred-line data transformation script with no comments and no tests. Instead of stepping through it with a debugger for an afternoon, I asked the model to explain the script in plain English and to draw a dependency graph of the functions.

The output gave me a map: which functions mutate shared state, which ones are pure, and where the input schema changes shape. I used that map to write characterization tests before I touched any logic. Without it, I would have introduced a regression in the date-formatting branch within an hour.

## 4. Refactoring with constraints

I use AI for refactoring only when I can give it hard constraints. For example, I asked it to convert a nested callback structure in Node.js to async/await while preserving the exact error-handling order. I also told it not to change any public function names.

After the suggestion, I:

1. Run the existing test suite.
2. Diff the output against the original to spot silent behavior changes.
3. Check that no new dependencies were introduced.

I treat the AI output as a draft pull request, not a finished change.

## The honest limitation

AI writes code that looks correct but can fail silently on edge cases I have not thought of. It is especially weak at understanding the full context of a distributed system—it sees the file I give it, not the three other services that consume its output. I have shipped one subtle bug because I accepted a suggested refactor that changed the order of asynchronous operations in a way that mattered only under load. Now I require a test for every AI-generated block that touches
