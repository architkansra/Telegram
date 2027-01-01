# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Things

I used to keep a text file of boilerplate snippets for every project. When I needed a React form handler, a database migration, or a Jest test suite, I copied and pasted from that file, then spent twenty minutes fixing variable names and edge cases. Now I ask an AI assistant to draft it, and I spend those twenty minutes reviewing and integrating instead of typing from scratch.

Here is the workflow that actually works for me, with the tools and numbers I track.

## 1. I treat the AI as a junior pair programmer, not an autopilot

I run GitHub Copilot inside VS Code and use Cursor for larger refactors. For architecture questions or unfamiliar libraries, I paste error messages and code blocks into ChatGPT or Claude. I never paste production secrets, API keys, or customer data into any of them.

My rule is simple: if the AI writes it, I read it. Every line. I have caught AI-generated functions that imported nonexistent packages, used deprecated methods, or silently returned `null` instead of throwing an error.

## 2. The prompt template I reuse

For feature work, I use a consistent prompt structure:

```
Context: I am working in a [language] project using [framework]. The codebase follows [style guide or pattern].

Task: Write a function that [specific behavior].

Constraints: Handle [error case], return [type], and do not use [library or pattern].

Tests: Include unit tests for [happy path] and [edge case].
```

Being specific about constraints cuts down on back-and-forth. A vague prompt like "write a login component" returns generic code I have to rewrite. A constrained prompt returns something I can merge in under ten minutes.

## 3. Where I see the biggest time savings

Boilerplate is the clearest win. Writing a standard CRUD controller, a form validation schema, or a Dockerfile used to take me forty-five minutes. With an AI draft, I am usually done in eight to twelve minutes, including review.

Debugging is the second win. When I paste a stack trace and the surrounding function, the AI often spots the off-by-one error or the missing null check I stared past for twenty minutes. I estimate I save roughly thirty to forty percent of my time on repetitive tasks. Complex logic and new domains do not get faster; they just get a starting point.

## 4. My review checklist before merging AI code

1. Run the existing test suite to confirm nothing broke.
2. Read the AI-generated code aloud to check for logic that compiles but does the wrong thing.
3. Verify every imported package exists in my lock file.
4. Write at least one test case the AI did not suggest.
5. Run a linter and type checker.

If I skip step two, I almost always regret it during code review.

## 5. The honest trade-off

AI writes plausible-looking code fast, but it also writes confident-looking code that is subtly wrong. I have merged AI suggestions that passed type checks but failed in production because they handled an edge case incorrectly. The time I save drafting is time I must spend reviewing. If I am not willing to review every line, I do not use the tool for that task.

## What I would tell someone starting out

Pick one repetitive task in your workflow—writing tests, generating API clients, or converting JSON to types—and automate the draft with AI. Measure how long it takes you to review and merge versus writing it yourself. Expand from there only where the review stays fast.

The goal is not to write less code. It is to ship correct code with less typing.
