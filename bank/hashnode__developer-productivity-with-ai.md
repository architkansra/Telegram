# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to keep a personal snippet library for everything: database connection strings, middleware boilerplate, test fixtures. I still have the library, but I rarely open it. AI handles the repetitive parts now, and I spend my actual coding time on architecture and edge cases.

Here is the setup I use and the specific workflows that changed my daily output.

## My stack

- **Editor:** Cursor, with GitHub Copilot disabled to avoid duplicate suggestions
- **Chat model:** Claude for architecture discussions and complex refactoring plans
- **Local context:** I paste my `package.json`, `tsconfig.json`, and the relevant interface definitions into the chat window before asking for code
- **Verification:** A terminal running `npm test` and `tsc --noEmit` in watch mode

I do not paste API keys, customer data, or internal authentication logic into any chat window. That boundary is non-negotiable.

## Workflow 1: Scaffolding new features

When I start a new endpoint, I write the route signature and the response type first, then ask the AI to generate the handler body.

**Before:** I spent twenty minutes writing validation, error handling, and database query boilerplate by hand.

**After:** I describe the input shape and the expected side effects, paste the Prisma schema snippet, and get a first draft in seconds. I then adjust the control flow and run the type checker.

Example prompt pattern I reuse:

> Write a TypeScript route handler for POST /invoices. Validate the body with Zod using this schema: [schema pasted]. Use the Prisma client to create the record. Return 409 on duplicate invoice number, 201 on success. Include JSDoc.

The output is rarely production-ready, but it saves me from typing the same `try/catch` blocks and response shapes for the tenth time.

## Workflow 2: Decoding error messages

I copy the full stack trace and the surrounding source file into the chat. I ask for the three most likely causes and a fix for each.

This is most valuable with opaque database errors or cryptic frontend hydration mismatches. The AI often spots a missing environment variable or a mismatched prop type faster than I can scan the documentation.

## Workflow 3: Refactoring legacy code

I select a function that has grown past one hundred lines, paste it with its unit tests, and ask for a version that reduces nesting and extracts pure functions.

I compare the refactored output against the existing test suite. If the tests pass and the cyclomatic complexity drops, I commit. If the AI introduces a library method I do not recognize, I reject it and write the version myself.

A concrete example: a report-generation function that mutated a global accumulator got rewritten into a chain of `map`, `filter`, and `reduce` calls. The line count dropped from 94 to 31, and the test file stayed green.

## Workflow 4: Writing tests I would otherwise skip

I write the happy-path test myself, then ask the AI to generate edge cases: empty arrays, null values, concurrent requests, invalid UUIDs.

I review each generated test before adding it. Some are nonsense. Others catch bugs I would have missed. The rule is simple: if I cannot explain why a test asserts what it asserts, it does not get committed.

## The honest limitation

AI writes code that looks correct but ignores your business context. It does not know that your staging database allows nulls while production does not, or that your payment provider retries idempotency keys differently than the documentation suggests. I have shipped AI-suggested code that passed local tests and failed in staging because it assumed a behavior specific to a different environment. I now treat every AI suggestion as an untrusted pull
