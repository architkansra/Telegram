# Developer productivity with AI

# AI Didn't Replace My Coding Process—It Changed Where I Spend My Time

I was debugging a pagination bug in a React table. Two hours in, I traced the issue to a memoization dependency array. I opened Copilot Chat, pasted the component, and asked why the table skipped page three when the filter changed. It flagged a stale closure in 10 seconds. I fixed it, added a test, and moved on. That task used to consume an entire afternoon. Now it takes a fraction of the time, but only because I know what to ask and how to verify the answer.

## Boilerplate and Scaffolding

When I start a new API endpoint, I do not type the route handler from scratch. I describe the contract to the AI: a POST route that accepts a JSON body, validates it against a Zod schema, writes to PostgreSQL, and returns a 201 with the created record. The AI generates the handler, the schema, and the error wrapper in about 30 seconds.

My rule is to treat that output as a first draft, not a final commit. I spend the next 10 minutes adjusting the error messages to match my project's conventions, removing unused imports, and ensuring the database column names match my migrations. Without that review pass, the code looks correct but fails in production because it references tables that do not exist yet.

The time savings are real. A route that used to take me 45 minutes now takes 12, including my review. The catch is that I cannot skip the review. AI-generated boilerplate often includes packages I do not use or patterns that conflict with my linting rules.

## Debugging and Log Analysis

Stack traces are where I see the biggest speedup. Instead of reading through 200 lines of minified source maps, I paste the error message and the surrounding function into the chat window. I ask it to explain the failure in plain language and suggest three likely causes.

Last month, a background job failed with a connection timeout. The AI pointed out that the database pool was exhausting its connections because the job spawned a new client inside a loop. I had missed that pattern during manual review because I was focused on the query itself. After applying the fix, the job ran reliably.

I always run the fix against a local database before deploying. AI can identify the likely cause, but it cannot see my network configuration or firewall rules, so its suggested fix might not apply to my environment.

## Writing Tests

I use AI to generate test cases for edge conditions I tend to overlook. I paste a pure function—say, a date-range validator—and ask for unit tests covering empty input, invalid formats, leap years, and time zones. It produces a Jest file with 12 cases in under a minute.

I then run the suite. Usually, two or three cases fail because the AI assumed a different date library or a different return shape. I fix those tests and add one of my own based on a real bug report from users. The result is a test file I would not have written manually, because I would have stopped at the happy path.

This workflow works best when the function is isolated. If the code depends on a third-party SDK, the AI invents mock objects that do not match the actual SDK interface. I keep my testable logic separate from side effects so the generated tests remain useful.

## Documentation and Onboarding

When I join a new codebase, I ask the AI to explain the directory structure and the data flow between the frontend and the API layer. I paste a few key files and request a map of how a user action travels from a button click to a database write.

The AI gives me a starting point, but I verify every claim by grepping the repository. It once told me a feature flag was checked in middleware when it was actually checked inside the controller. That mistake would have
