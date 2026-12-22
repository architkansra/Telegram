# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster Without Losing Judgment

I used to treat AI coding tools like a faster autocomplete. That mindset cost me review time, because I accepted plausible code I did not fully understand. Now I treat AI like a fast junior teammate: it produces drafts, I own the decisions.

My current workflow saves real time on routine work, but only because I put boundaries around it. On a typical 6-hour coding day, I log roughly 2.5 hours saved on boilerplate, tests, and documentation. I also spend about 45 minutes reviewing and correcting AI output. The net gain is still worth it, but it is not the “10x developer” fantasy.

## My Daily Setup

I keep three things open:

1. My editor with an AI assistant enabled for inline suggestions.
2. A separate chat window for larger design questions.
3. A terminal with my test and lint commands one keystroke away.

The separation matters. Inline suggestions are useful for local, well-understood edits. The chat window is for structure: API shape, database changes, error handling strategy, and migration plans. When I mix those roles, I get longer answers that are harder to verify.

My default rule is simple: AI may draft, but it may not decide architecture.

## The Workflow I Repeat

### 1. Write a two-sentence task brief

Before asking for code, I write the task in plain language. For example:

> Add a paginated endpoint for active users. It should accept `page` and `pageSize`, return total count, and reject invalid page sizes.

That sentence becomes my acceptance criteria. If the AI response does not satisfy it, I reject the draft.

### 2. Ask for a skeleton, not a finished feature

I rarely ask for complete production code. I ask for a skeleton with placeholders:

- Route definition
- Request validation
- Service method
- Repository query
- Response mapping
- Tests for happy path and invalid input

A skeleton gives me structure without hiding assumptions. I fill in business rules myself.

### 3. Run checks immediately

After inserting AI-generated code, I run the same checks I would run on my own code:

```bash
npm test
npm run lint
npm run typecheck
```

If any check fails, I do not ask the AI to “fix it” in a vague way. I paste the exact error and ask for the smallest change that resolves it. Vague repair requests create cascading edits.

### 4. Review the diff like a pull request

I read every generated line as if a teammate wrote it. I look for:

- Unused imports
- Swallowed errors
- Missing authorization checks
- N+1 queries
- Hard-coded values
- Tests that assert implementation details instead of behavior

This is the step most people skip. It is also the step that prevents AI from turning a speed gain into a maintenance problem.

### 5. Commit in small chunks

I commit after each coherent change: validation, service logic, tests, docs. Small commits make it easy to revert AI output without losing my own work.

## Where AI Helps Most

AI is genuinely useful in these areas:

### Boilerplate endpoints

For a standard CRUD endpoint, AI can produce a reasonable starting point in minutes. I still adjust naming, validation, and error responses, but the scaffolding saves effort.

### Test skeletons

I often ask for test cases based on behavior:

- Valid input returns expected payload
- Missing required field returns 400
- Unknown user returns 404
- Duplicate email returns 409

AI is good at expanding the list. I still rewrite assertions to match my domain language.

### Regex and parsing

I use AI to draft regular expressions, then test them against real examples. I never trust a regex I have not run through a test suite.

### Refactors with clear rules

For mechanical changes, AI works well. Examples: renaming a concept across files, converting callbacks to async/await, or replacing a deprecated API call. I define the rule, review the diff, and run tests.

### Documentation drafts

AI can turn function signatures and comments into a first-pass README section. I edit for accuracy because generated docs often overstate guarantees.

## Where I Do Not Use AI

I avoid AI for security-sensitive logic, billing calculations, permission checks, and anything involving user data deletion. Those areas require explicit reasoning and auditability. I also avoid AI when I am still unsure what the feature should do. Generating code before clarifying requirements just produces
