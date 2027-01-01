# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I was stuck on a regular expression for parsing ISO timestamps in a legacy Node.js service. After twenty minutes of adjusting capture groups, I pasted the failing snippet into a chat window and asked for a version that handled optional timezone offsets. It returned a working pattern in ten seconds. I dropped it into the codebase, ran the test suite, and moved on. That moment changed how I write code, but it also taught me where to draw the line.

Here is the system I use, the numbers I track, and the one trade-off I accept.

## 1. I treat autocomplete as a draft, not a final answer

I keep an AI-powered inline completion tool active in my editor. It suggests the next ten to thirty lines as I type. I accept roughly one in three suggestions. When I accept one, I read every line before I save the file. I never let AI-generated code reach a pull request without executing it locally.

Typical flow:
1. Write the function signature and a one-line comment describing intent.
2. Pause and let the inline suggestion appear.
3. Accept, reject, or modify in place.
4. Run the relevant unit test immediately.
5. Commit only if I can explain what each line does.

This cuts the time I spend on standard CRUD controllers and data transfer objects by about half, but it does not remove the review step.

## 2. I use chat for tests and edge cases

Writing tests used to feel like a chore I deferred. Now I feed the implementation to a chat interface and ask it to generate test cases for happy paths, null inputs, and invalid types. I copy the output into my test file, then delete anything that tests behavior my code does not actually have.

Example steps:
- Paste the source function into the chat.
- Request five unit tests covering success, empty input, type mismatch, and network failure.
- Paste into the test runner.
- Fix imports and mocks manually.
- Run the suite.

This reduces test-writing time from roughly forty minutes to twelve minutes per module, but I still write the integration tests by hand because AI tends to invent external service responses that do not match reality.

## 3. I ask AI to explain unfamiliar code before I refactor it

When I inherit a module with no documentation, I paste a block of twenty to fifty lines into a chat and ask for a plain-language summary. I compare the explanation against the actual logic. If the AI misreads a loop condition or misses a side effect, I know the code is risky to touch.

I use this for:
- Deciphering regex patterns
- Tracing state changes in Redux-like stores
- Understanding database migration order

The rule is simple: if I cannot summarize the code myself after reading the AI explanation, I do not refactor it. I add tests first, then change one line at a time.

## 4. I automate boilerplate, not architecture

I let AI generate:
- Interface definitions from JSON schemas
- Standard error-handling wrappers
- CSS class names for utility-first frameworks
- Seed data for local databases

I do not let AI choose:
- Database schema design
- API boundary structure
- Authentication flow
- Concurrency model

Those decisions require context about users, infrastructure, and business rules that a chat window does not have.

## The honest limitation

AI confidently invents functions and imports that do not exist. I once spent two hours debugging a runtime error caused by a hallucinated helper method from a popular library. The method looked real, matched the library's naming convention, and appeared in multiple generated snippets. It was not in the actual package. Since then, I verify every unfamiliar API call against official documentation before I trust it. AI speeds up typing, but it does not replace verification.

## What I track

I keep a
