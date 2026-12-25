# Developer productivity with AI

# How I Use AI to Ship Code Faster (Without Losing Control)

I spent an entire afternoon once manually writing boilerplate for a new API endpoint: the route handler, the validation schema, the service layer, and the repository methods. It was repetitive, and I knew I would do the same thing again soon. That was the moment I stopped treating AI as a novelty and started treating it as a pair programmer.

Here is how I actually use it, with the tools and numbers I track.

## 1. Boilerplate generation with GitHub Copilot

I keep Copilot enabled in my editor for inline completion. When I start a new service file, I write a comment describing what the function should do, then let Copilot suggest the implementation.

Example:

```typescript
// Fetch user preferences from cache, fall back to database, and merge defaults
async function getUserPreferences(userId: string): Promise<UserPreferences>
```

Copilot usually fills in the cache lookup, the database fallback, and the merge logic. I rarely accept the first suggestion verbatim. I review it, adjust the error handling, and rename variables to match my codebase conventions. This cuts the time to write a standard CRUD service from roughly 45 minutes to about 10 minutes.

## 2. Multi-file refactoring with Cursor

When I need to rename a domain concept across ten files—for example, changing `Customer` to `Client` throughout the domain layer—I use Cursor’s chat interface with the codebase indexed. I ask it to find every occurrence and propose the edits. I review each change in the diff view before accepting.

This is faster than global find-and-replace because the model understands context. It knows the difference between a `client` HTTP request and a `Client` domain entity. A refactor that used to take me an hour of careful searching now takes fifteen minutes, most of which is review time.

## 3. Debugging with stack traces

When I hit an error I have not seen before, I copy the full stack trace and the relevant function into a chat window with Claude or ChatGPT. I ask: “What are the most likely causes of this error, and what should I check first?”

The model often points me to a specific line—an unhandled promise rejection, a missing environment variable, or a type mismatch. I still verify everything against the official documentation, but the model narrows the search space significantly. I estimate this saves me twenty to forty minutes per obscure bug.

## 4. Writing tests for edge cases

I write the happy-path tests myself, then ask the AI to generate edge cases. For a function that processes a list of orders, I prompt:

> Generate test cases for: empty input, null items, negative prices, duplicate order IDs, and rate-limit responses.

I paste the output into my test file, then trim or adjust anything that does not match my testing library’s syntax. I have found this catches boundary conditions I would otherwise forget until production.

## 5. Architecture decisions

For bigger decisions—choosing between a message queue and a webhook, or structuring a multi-tenant database schema—I describe my constraints and ask for trade-offs. I treat the response as a starting point for discussion, not a final answer. I usually end up combining two or three of the model’s suggestions with my own experience.

## The trade-off

The biggest limitation is confidence without correctness. AI will suggest a library function that does not exist, an outdated API, or an import path from a different version of a framework. It sounds certain. I have lost time chasing down hallucinated methods before I realized the suggestion was invented. Because of that, I never commit AI-generated code without running it through my test suite and checking the official documentation.

## My current stack

- **Editor:** Cursor (with Copilot also installed)
- **Chat:** Claude and
