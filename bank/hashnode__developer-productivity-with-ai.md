# Developer productivity with AI

# How I Use AI to Ship Code Without Losing Context

I spent three hours tracing a null pointer through a legacy checkout service. The bug lived in a helper function no one had touched in years. I fed the file to an AI chat window and asked it to explain the data flow. It flagged the exact line where a nullable result was being dereferenced. I fixed it in ten minutes. That afternoon convinced me AI belongs in my editor, but only if I treat it like a junior developer who writes fast and needs constant supervision.

Here is the system I use, the tools I reach for, and the one trade-off I cannot ignore.

## My Core Rule

AI writes drafts. I write contracts.

If I cannot explain a line of code in a code review, I do not commit it, regardless of who suggested it. This means AI handles repetition, and I handle correctness.

## Tool 1: Inline Autocomplete for Boilerplate

I use an inline AI assistant inside my editor. When I start a new service, I write the function signature and a docstring describing inputs and outputs, then let autocomplete suggest the body.

Example: I need a middleware function that validates a JWT and attaches the user ID to the request context.

I type:

```go
// validateJWT checks the Authorization header and sets ctx.UserID.
// Returns a 401 if the token is missing or invalid.
func validateJWT(next http.Handler) http.Handler {
```

The assistant fills in the header parsing, the token verification call, and the error response. I then change three things:
1. The error message format to match our logging standard.
2. The header name from `Authorization` to `X-Auth-Token`, because that is what our gateway sends.
3. The return type so it fits our existing middleware chain.

This pattern saves me from typing the same `if err != nil` blocks and response writers over and over. I estimate I generate roughly 150 lines of boilerplate per week this way.

## Tool 2: Chat Interface for Architecture

When I am not sure how to structure something, I open a separate chat window and paste the surrounding code. I ask specific questions, not vague ones.

Instead of "How do I build an API?", I ask:

> Given this Express route handler and this Postgres schema, where should I put the business logic so it can be reused by both the REST handler and a future CLI command?

The answer usually suggests a service layer. I adapt it to my folder structure. I never copy-paste the full response. I extract the principle and rewrite the code in my own style.

I use this for:
- Refactoring a large switch statement into a strategy pattern.
- Choosing between pagination with `LIMIT/OFFSET` versus cursor-based pagination.
- Writing a Dockerfile for a language I do not use daily.

## Tool 3: Test Generation as a Safety Net

After I write a function, I ask the AI to generate test cases, especially edge cases.

Input: a function that calculates a discount percentage based on customer tier and order total.

AI output might include:
- Zero-dollar order.
- Negative discount (should clamp to zero).
- Unknown customer tier (should fall back to standard).
- Order total exactly at the tier boundary.

I run these tests. If the AI missed a case my business logic requires, I add it. If the AI invented a case that does not exist in our domain, I delete it. The value is not that the tests are perfect; it is that I get a starting suite in seconds instead of minutes.

## My Daily Workflow

1. Open the file I am going to edit.
2. Write a comment describing what the next block should do.
3. Let autocomplete suggest the implementation.
4. Read every line. If I do not understand a line, I rewrite it until I
