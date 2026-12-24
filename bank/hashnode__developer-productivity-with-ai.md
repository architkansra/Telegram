# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Control of It)

I've been writing software professionally for six years, and over the last two I've slowly built an AI-assisted workflow that cut my feature cycle time roughly in half. Not by handing everything to a model — that's a trap I fell into early and it cost me a week of debugging. This is the setup that survived.

## The Stack

I use three tools, each for a different job:

- **Cursor** as my editor, with Claude and GPT-4o available inline. Cost: $20/month.
- **Aider** in the terminal for multi-file refactors where I want git history to stay clean. Cost: free, pay-per-token API usage, roughly $8–15/month for me.
- **GitHub Copilot** in VS Code on the rare occasions I pair-program or work on a machine without Cursor. Cost: $10/month.

Total: about $40/month. The ROI is embarrassing. I'd pay ten times that.

## The Workflow That Actually Works

### 1. Boilerplate and scaffolding: full delegation

Routes, CRUD endpoints, form validation schemas, test setup files — I let the model write these cold. I review, tweak naming, commit. This is where I save 30–40% of my time, and it's the lowest-risk delegation because the patterns are well-established.

A concrete example: last month I needed 14 API endpoints for a resource-management service. I wrote a spec in a markdown file (about 400 words), pointed Aider at it, and had working endpoints with Zod validation and integration tests in roughly 25 minutes. Hand-written estimate: four to five hours.

### 2. Logic and algorithms: AI drafts, I reason

For anything with branching logic or non-obvious invariants, I ask the model for a draft, then read it line by line as if a junior developer wrote it. I'm looking for off-by-one errors, swallowed exceptions, and assumptions about input shapes. I find at least one real bug in roughly 60% of AI-drafted logic blocks. That number is why I never merge without review.

### 3. Debugging: AI as a second pair of eyes

I paste the failing test, the relevant code, and the stack trace into Cursor's chat. The model is good at spotting the obvious thing I missed because I've been staring at it for an hour. It's bad at knowing which of five similar-looking functions is actually the culprit. I still isolate the blast radius myself.

### 4. Refactoring: small, verified steps

Big refactors with AI produce big broken diffs. I break them into steps of 50 lines or fewer, run tests after each, and commit. If a step breaks something, I revert and re-prompt with the failure output. This is slower than a single big prompt, but faster than fixing a 2,000-line diff I don't understand.

## The Rules I Follow

1. **Never let the model write code I can't read.** If it generates something I don't fully understand, I rewrite it by hand or ask it to explain until I do.
2. **Tests before trust.** I write or generate tests before accepting any non-trivial change. If the model can't make the tests pass, the change doesn't ship.
3. **One concern per prompt.** Mixing "add caching" with "rename the field" in one request produces tangled diffs. Separate prompts, separate commits.
4. **Context hygiene.** I curate what files the model sees. Dumping the whole repo in context gives worse results than giving it the three files that matter.

## The Honest Limitation

AI tooling is weakest on codebases with implicit conventions — the unwritten rules that live in your team's head. On a greenfield project with clear patterns, it's magic. On a five-year-old monolith with three generations of abstraction layers, it confidently produces code that compiles but violates conventions nobody documented. I now spend an extra hour writing a "conventions" markdown file for any legacy repo before I'll use AI on it, and even then I expect to correct stylistic drift manually.

The other trade-off: I'm slower at writing code I didn't think through. Muscle memory for common patterns is a real asset, and I've noticed it atrophying slightly. I compensate by writing small things by hand on weekends — a habit I'm oddly grateful for.

## What I'd Tell Someone Starting Today

Don't optimize for the model. Optimize for the review. The developers who get real value from AI aren't the ones who prompt fastest — they're the ones who review fastest and catch what's wrong. Spend your first month building the habit of reading every line the model produces. The speed comes after that, and it stays.
