# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I almost cancelled my AI coding assistant subscription after the first week. The first suggestion it gave me was a function that looked right, compiled, and quietly corrupted a JSON payload on edge cases. I spent two hours debugging what I thought was my bug. That was the week I learned the real rule: treat AI like a very fast junior developer who never gets tired and never gets offended when you rewrite their work.

Fast forward, and I use AI tools on most days. Not for everything. For the right things, the speed gain is real and measurable.

## Where the time actually goes

Before AI, my week looked roughly like this on a typical 40-hour project:

- 12 hours: boilerplate and glue code (DTOs, mappers, config, CRUD scaffolding)
- 8 hours: writing and fixing tests
- 6 hours: reading docs and hunting for the right API call
- 6 hours: refactoring and cleanup
- 8 hours: actual feature logic

The first three buckets are where AI pays for itself. The last one is where it can quietly cost you.

## My stack and what each tool is for

I keep three tools in rotation, and I assign them jobs based on their strengths.

**Cursor** — my primary editor. I use it for multi-file edits, refactors across a module, and "explain this codebase" sessions when I inherit something. The inline diff review is the feature I rely on most.

**GitHub Copilot** — inline completions while typing. Best for repetitive patterns: test cases, mapping functions, switch statements, config objects. I accept maybe one in three suggestions; the rest I edit or reject.

**Claude / ChatGPT in a separate window** — architecture discussions, drafting PR descriptions, rubber-ducking a stuck bug, and generating one-off scripts (migrations, data transforms). I paste context deliberately rather than dumping the whole repo.

## The workflow that stuck

1. **Write the contract first.** I write the function signature, docstring, and expected inputs/outputs before asking for a body. This forces me to think and gives the model constraints.
2. **Prompt with a slice, not the whole repo.** One file plus its tests plus the relevant interface. Smaller context, better suggestions.
3. **Review the diff line by line.** Every line. No exceptions. This is the tax that makes the speedup safe.
4. **Run the test suite immediately.** If there are no tests, I write a quick smoke test before accepting anything non-trivial.
5. **Commit small.** AI-assisted changes get smaller commits so I can bisect later.

## Where it bites (the honest part)

The limitation that matters most to me: AI is confidently wrong about APIs that changed after its training cutoff, and it will invent method signatures that look plausible. I have caught it hallucinating a database driver option, a framework lifecycle hook, and a CLI flag. None of them threw at compile time in my case. Two of them failed in production.

My trade-off rule: **AI writes the first draft; I own the second.** If I cannot explain every line in the final diff, it does not get merged. That rule has saved me more than once, and it is the reason I still write complex, novel logic by hand. The model is great at the known; it is unreliable at the new.

A second cost: skill atrophy. When I lean on autocomplete for a year, I get slower at reading unfamiliar code without assistance. I counter this by doing one "no AI" task per week — usually a tricky bug or a small feature — to keep the muscle.

## A concrete example

Last quarter I had to migrate ~200 stored records from a legacy shape to a new schema, with validation and a dry-run mode. I wrote the spec and types by hand (15 minutes), gave the model the types plus a sample input/output, and got back ~160 lines of transform logic. I rewrote the error handling entirely, added three edge cases it missed (null arrays, duplicate IDs, timezone offsets), and added 22 tests. Total time: about 2 hours. By hand, I estimate 5-6. The ratio held because the task was repetitive and well-specified — exactly the profile AI handles well.

## Closing thought

AI did not make me a 10x developer. It made the boring 60% of my work take 60% less time, which left more room for the work that actually needs a human. The trap is forgetting which is which.

If you are starting out: pick one tool, use it for two weeks on only boilerplate and tests, review everything, and measure. If it does not save you time on that narrow slice, it will not save you time anywhere.
