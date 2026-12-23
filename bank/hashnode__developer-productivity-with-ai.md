# Developer productivity with AI

# How I Use AI to Ship More Code Without Surrendering Judgment

I did not get a magical 10x multiplier from AI. What I got was the removal of the slowest parts of my day: boilerplate, mechanical refactors, test scaffolding, and the first draft of documentation. The speed gain is real, but only because I treat the assistant like a fast junior developer, not an architect.

## The rule I keep: AI writes drafts, I own decisions

My default is simple: the assistant can propose code, but every line that reaches production passes through my review, my tests, and my understanding of the system. If I cannot explain a change in plain language, it does not merge. That one rule prevents most of the quiet damage AI can cause.

## My actual workflow

### 1. Shrink the task before opening the prompt

I never paste an entire feature request into a chat box. I reduce the work to one behavior change, such as "add rate limiting to the password reset endpoint" or "make the invoice export include refunded line items." Smaller tasks produce smaller diffs, and smaller diffs are easier to verify.

### 2. Ask for the smallest useful diff

I explicitly ask for the minimal change, not a rewrite. A prompt like this works well:

```text
Context:
- Framework: Express + TypeScript
- Existing behavior: POST /reset-password sends an email and returns 204
- New requirement: limit each email address to 3 requests per hour

Return:
1. The smallest code diff
2. Any new tests needed
3. Risks or edge cases

Do not refactor unrelated code.
```

That last sentence matters. Without it, assistants often "improve" surrounding code and hide the real change inside cosmetic edits.

### 3. Make tests the referee

I run the existing suite before touching anything, then again after the change. If the project has weak coverage, I ask the assistant to write tests for the changed behavior first, review those tests myself, and only then implement the change.

A typical loop looks like this:

```bash
npm run typecheck
npm test -- --runInBand
```

If the assistant suggests a dependency, I check whether it is already in `package.json`. If not, I either remove it or justify it. Extra dependencies are one of the easiest ways for AI-generated code to create long-term maintenance cost.

### 4. Keep context boring and specific

I paste the relevant function, its callers, the failing test, and the schema or type definition. I do not paste whole files unless the file is genuinely small. Long context invites hallucinated imports and invented helper functions.

I also name constraints directly:

- "Do not change the public API."
- "Preserve existing error messages."
- "Use the existing logger, not console.log."
- "No new dependencies."

### 5. End with a manual read-through

Before committing, I read the diff as if a teammate submitted it. I look for fake imports, accidental complexity, swallowed errors, and changes to names or formatting that add noise. The assistant is fast at generating code, but it is not accountable for production behavior.

## Where it saves the most time

The biggest wins are repetitive, well-bounded tasks:

- Converting a Zod schema into TypeScript types
-
