# Developer productivity with AI

# How I Cut My Feature Delivery Time in Half With AI — Without Shipping Broken Code

I've been writing production code for about nine years, and for most of that time my workflow looked identical to everyone else's: read the ticket, sketch a design, write code, write tests, open a PR, get reviewed, fix comments, merge. A medium feature — say, a new API endpoint with validation, persistence, and tests — usually took me two to three days. Not because the typing was slow, but because of the context switching: remembering how our auth middleware worked, checking the schema conventions, digging through old PRs to see how we'd handled a similar edge case.

About a year ago I started using AI tools seriously — not as a chat window I paste snippets into, but as part of the actual editing loop. My feature delivery time dropped to roughly one day for the same class of work, and my PRs got smaller and more focused. This article is the workflow that got me there, the tools I actually use, and the one trade-off that nearly burned me.

## The Setup I Actually Use

I tried a lot of configurations before settling. Here's what stuck:

- **Editor:** Cursor, with Claude 3.5 Sonnet as the default model and GPT-4o as a fallback for quick completions.
- **Terminal agent:** `aider` for cross-file refactors and git-aware edits. I keep it running in a tmux pane.
- **CLI helper:** a small shell function that pipes a git diff into Claude and asks for a review comment.
- **Rules file:** a `.cursorrules` (and an equivalent `aider` conventions file) that describes our stack, naming conventions, and "never do X" rules. This is the single highest-leverage file in the whole setup.

The rules file is short — about 40 lines. It says things like: "We use Zod for validation. Controllers never touch the DB directly. Every new endpoint needs a test in `tests/integration/`. Use `Result<T, E>` for errors, never throw." That's enough to keep the model aligned with the codebase instead of inventing its own style.

## The Workflow, Step by Step

Here's what building a feature actually looks like now.

### 1. Write the contract first, by hand

I still write the TypeScript interface or the Zod schema myself. This is the part I refuse to delegate. If the data shape is wrong, everything downstream is wrong, and no model will catch that for you because it doesn't know your business rules. I spend 10–15 minutes here and it pays off for the rest of the feature.

### 2. Hand the model a scoped prompt

Instead of "build me an endpoint," I give it a constrained task with the contract attached:

```
Implement the POST /users/invite endpoint.
Contract: see src/schemas/invite.ts
Rules: controller calls InviteService.invite(); service calls UserRepository and EmailService.
Add integration test in tests/integration/invite.test.ts covering: valid invite, duplicate email, missing permission.
Do not add new dependencies.
```

With the rules file loaded, the model produces code that looks like ours. I review it in the diff view, accept or reject hunks, and it usually takes one or two rounds of "also handle the case where X" before it's done.

### 3. Let the agent run the tests, not just write them

This is where tools like `aider` earn their keep. I'll ask it to run the test suite and fix failures autonomously. The loop — write code → run tests → read failure → patch → rerun — is exactly what I'd do manually, and the agent is faster at the mechanical part. On a typical feature this saves me 30–60 minutes of "oh, I forgot to await that promise" debugging.

### 4. Generate the boring half of the PR

I have a small prompt template for the PR description: "Summarize this diff in 3 bullets, list the test coverage added, and flag anything that needs manual review." I then edit it, because the model overstates its own work. But it gives me a skeleton in 10 seconds instead of 5 minutes.

### 5. Review my own diff with a second model

Before I request human review, I pipe the diff through a different model than the one that wrote it. If Claude wrote the code, I ask GPT-4o to review it. The fresh model catches things the author-model is blind to — usually a missing null check or an inconsistent error code. I'd estimate this catches 2–3 real issues per week.

## The Numbers

Roughly, on a medium feature (one new endpoint, one service method, 2–3 tests, one migration):

| Task | Before | After |
|---|---|---|
| Design + contract | 30 min | 15 min |
| Implementation | 3–4 h | 45 min |
| Tests | 1.5 h | 30 min |
| Self-review + PR | 30 min | 15 min |
| **Total** | **~6 h** | **~1.75 h** |

That's not a 2x improvement; it's closer to 3x on the mechanical parts. The parts that didn't shrink — design discussions, code review with teammates, debugging a real production issue — are the parts that were never typing-bound in the first place.

## The Honest Trade-Off

Here's the limitation I promised: **AI makes me faster at producing code I'm not yet confident in.** When I'm working in a part of the codebase I know well, I catch every mistake the model makes. When I'm in unfamiliar territory — a new library, a part of our system I've never touched — I ship code that looks right and isn't. I've caught myself accepting a PR that used a deprecated API because the model suggested it confidently and I didn't have the mental model to push back.

My mitigation is boring but it works: **I require myself to explain any code I didn't write, out loud, before merging.** If I can't, I rewrite it by hand. This cost me two evenings early on. It has cost me zero production incidents since.

The second, smaller trap: context windows. On large refactors the model loses track of files it saw ten messages ago and quietly reverts a change. I now scope agent tasks to "files
