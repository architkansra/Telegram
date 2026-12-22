# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Trusting It Blindly

I've been writing production code for over a decade, and AI assistants have changed my day-to-day more than any tool since Git. They haven't replaced thinking. They've just moved the bottleneck from typing to reviewing.

Here's the workflow I've settled on after months of trial and error.

## The 80/20 Rule I Actually Follow

AI is great at the boring 80%: scaffolding, boilerplate, repetitive transformations, regex, glue code, test cases for obvious branches. It is mediocre at the remaining 20%: architecture decisions, concurrency bugs, edge cases in business logic, performance tuning.

So I split the work accordingly. I spend my brain on the 20%. I let the model handle the 80%. The trick is not letting the 80% quietly become the 20%.

## My Daily Setup

- **Editor**: VS Code with Copilot for inline completions. I accept maybe 30% of suggestions, reject the rest without reading them deeply. Fast tab, faster esc.
- **Chat model**: Claude or GPT-4 for multi-file reasoning, refactors, and "explain this stack trace." I paste the actual error plus surrounding code, never just the error.
- **Terminal**: a small script that pipes `git diff` into the chat model with the prompt "list the 3 most likely bugs introduced by this diff." I run it before every commit.

That pre-commit check alone has caught real issues: a missing `await`, a swapped argument order, a `null` check that silently became `undefined`.

## The Workflow in Five Steps

1. **Write the contract first.** Types, function signatures, and a failing test. No AI yet. This takes 10 minutes and saves hours.
2. **Ask for the skeleton.** Prompt with the contract plus constraints: "Implement using only standard library. No external deps. Handle empty input." Constraints reduce hallucination dramatically.
3. **Read the diff like a PR from a junior dev.** Line by line. I'm looking for invented APIs, swallowed errors, and magic numbers.
4. **Run tests, then ask for missing cases.** "What inputs would break this?" I add the ones that are plausible, ignore the absurd ones.
5. **Refactor by hand.** AI code is usually correct but rarely clean. I rename variables, extract helpers, simplify control flow. Ten minutes of polish makes it maintainable.

## Numbers I've Measured

On a typical feature that used to take me two days:

- Scaffolding and boilerplate: from ~3 hours to ~40 minutes
- Test writing: from ~2 hours to ~45 minutes
- Review and cleanup: up about 45 minutes (this is the tax)
- Net savings: roughly 6-8 hours per week on a 40-hour schedule

The cleanup tax is real and often ignored. People count the time saved typing and forget the time spent reading.

## Where AI Actively Hurts

- **Unfamiliar codebases.** It confidently invents file paths and function names that don't exist. I've merged a "fix" that referenced a module that was never imported. Now I always verify paths with `grep` before trusting suggestions.
- **Subtle state bugs.** Race conditions, stale closures, off-by-one in pagination. Models pattern-match on syntax; they don't simulate execution. I never accept AI code touching shared state without a test.
- **Security-sensitive paths.** Auth, crypto, input validation. I write these by hand. The cost of one hallucinated `jwt.verify` with `algorithms: ['none']` is not worth the speed.

## The Trade-Off I Accept

Speed versus understanding. When I accept a 200-line generated function, I understand less of my own codebase than when I wrote it. Six months later, debugging that function costs more than writing it would have.

My rule: if I can't explain every line to a teammate in 60 seconds, I rewrite it. Not because the code is wrong, but because future-me needs to own it.

## A Few Prompts That Actually Work

- "Here's the function signature and a test. Implement it. If you're unsure about an edge case, list it instead of guessing."
- "Review this diff for bugs only. Ignore style. Output: file, line, issue, severity."
- "I need to migrate from library A to library B. Give me the mapping table of equivalents, then the code changes file by file."

The phrase "list uncertainties instead of guessing" is the single biggest quality lever I've found. It turns confident hallucinations into explicit TODOs.

## Honest Limitation

AI makes me faster at writing code and slower at reading it, because there's simply more of it. My review load has grown faster than my output. If your team adopts these tools, budget for review capacity, not just coding capacity. Otherwise you ship more bugs, faster.

That's the whole game: use it for throughput, never for judgment. The judgment is still yours.
