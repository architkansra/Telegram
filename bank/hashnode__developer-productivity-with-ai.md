# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend the first hour of every coding session writing boilerplate: setting up interfaces, mocking API responses, and wiring up dependency injection. That changed when I stopped treating AI as a code generator and started treating it as a pair programmer with a very fast typing speed.

Here is the workflow I have used across three different codebases.

## 1. I describe the interface before I write the implementation

Before I open a new file, I write a short spec in a comment block:

```typescript
// Input: user ID, date range
// Output: filtered transaction list sorted by date
// Error: throw NotFoundError if user does not exist
```

I feed that comment to GitHub Copilot and ask it to generate the function signature and JSDoc. This takes about 30 seconds. The important part is that I edit the signature myself before accepting any implementation. If the AI suggests a parameter name that does not match our domain language, I change it. This keeps the codebase consistent and prevents me from blindly accepting naming conventions that clash with existing code.

## 2. I use AI for test scaffolding, not test logic

Writing tests used to feel like a tax on feature work. Now I write the happy-path test by hand, then ask the AI to generate edge cases:

- empty input array
- null values in nested objects
- rate-limit response from upstream API

I review every generated test case. About one in five contains an incorrect assertion or imports a mock that does not exist in our project. I delete those and keep the rest. This step typically saves me 15 to 20 minutes per feature.

## 3. I refactor with multi-file context

When I need to rename a service across five files, I open Cursor with the relevant folder indexed. I type:

```
Rename PaymentProcessor to TransactionHandler and update all imports, constructor calls, and test mocks.
```

The tool proposes changes across 12 files. I review the diff file by file. I accept the import changes immediately, but I manually verify constructor calls because AI sometimes misses indirect instantiation through dependency injection containers. A refactor that used to take two hours now takes 25 minutes.

## 4. I keep a project context file

I maintain a single `AI_CONTEXT.md` file in the repository root. It contains:

- Tech stack and version numbers
- Common patterns (error handling, logging, validation)
- Internal API endpoints and their response shapes
- Naming conventions for variables, constants, and events

When I start a new chat session, I paste this file as context. This reduces hallucinated library names and prevents the AI from suggesting patterns that contradict our architecture. I update the file whenever we adopt a new library or deprecate an old one.

## 5. I verify every suggestion against documentation

AI tools are confident about outdated API signatures. I have seen Copilot suggest a method that existed in a library two major versions ago but was removed in the current release. I never paste AI-generated code into a production branch without checking the official documentation for the exact version we use. This verification step adds about five minutes per complex suggestion, but it prevents debugging sessions that last hours.

## The honest trade-off

Using AI this way makes me faster at writing code, but it also makes me slower at reading it. When I return to a file three months later, I sometimes struggle to remember why a particular helper function exists because I did not write every line myself. I mitigate this by writing detailed commit messages and keeping the `AI_CONTEXT.md` file current, but the cognitive gap remains.

If you adopt this workflow, start with one file type—tests or boilerplate—and expand only after you trust the review process. The goal is not to let AI write your code. It
