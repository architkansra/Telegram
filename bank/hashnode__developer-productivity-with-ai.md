# Developer productivity with AI

# AI in My Daily Development Workflow

The first time I asked an AI to write a database migration, it invented a column type that doesn't exist in PostgreSQL. I caught it during review, but the mistake cost me twenty minutes. That taught me the rule I still follow: AI writes the draft, I write the contract.

Here is how I use AI in my actual development work, with the tools, steps, and numbers I rely on.

## 1. Boilerplate and scaffolding

I do not start new files from a blank editor. When I need a React component, an Express route, or a SQL schema, I write a comment describing the interface first, then let the AI suggest an implementation.

Example comment I use:

```ts
// Create a React component called UserTable.
// Props: users: User[], onDelete: (id: string) => void.
// Requirements: sortable columns, loading state, empty state, TypeScript strict mode.
```

I accept the suggestion, then delete anything I do not need. A standard CRUD endpoint that used to take me forty minutes now takes ten, including review. I keep a personal snippets file of prompts that worked well so I do not rewrite them from memory.

## 2. Debugging stack traces

When an error appears, I copy the stack trace and the surrounding function into a chat window. I never paste API keys, database credentials, or customer data. I ask for the three most likely causes and a fix for each.

I usually get a useful hint within two prompts. The AI often spots a null reference or a mismatched type that I glossed over because I had been looking at the same screen for an hour. I treat the answer as a lead, not a solution. I verify the fix in a local test before I merge anything.

## 3. Explaining legacy code

I inherit codebases with functions that have no comments and no tests. I paste a single function into the AI and ask:

- What does this function do?
- What are the edge cases?
- Where is the likely bug?

This gives me a map to explore. I write unit tests based on the AI's description of edge cases, then run them against the real code. If the tests fail, I know the AI's explanation was wrong or incomplete. That verification step is non-negotiable.

## 4. Refactoring without breaking things

Before I refactor, I ask the AI to generate unit tests for the existing code. I run those tests to establish a baseline. Then I ask for a refactored version and run the same tests again. If the tests pass, I have confidence the behavior did not change.

I do not let the AI refactor across multiple files at once. I do one function or one module at a time, review the diff, and commit before moving on. This keeps the changes small enough to reason about.

## 5. Commit messages and pull requests

I write the code changes first, then ask the AI to draft a commit message and a PR description based on the diff. I edit the draft heavily. The AI tends to be vague ("fixes various issues"), so I replace that language with specific details about what changed and why.

A good PR description from this process includes:

- What the change does
- How to test it
- Any breaking changes
- Links to related issues

This takes me about two minutes instead of fifteen, and the result is clearer because I am not staring at a blank text box.

## The honest limitation

AI writes plausible code, not correct code. It will suggest a library function that does not exist, an API parameter that was deprecated two versions ago, or a security pattern that looks right but leaks data. I review every AI suggestion line by line, and I never merge AI-generated code without running the existing test suite. The time I save on drafting is spent on verification.
