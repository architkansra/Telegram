# Developer productivity with AI

# How I Cut My Shipping Time by Roughly a Third Using AI — Without Trusting It Blindly

I've been shipping code for about eight years, and for the last two I've been leaning hard on AI assistants. Not as a replacement for thinking — as a power tool. The honest summary: I ship about 30% faster, but only because I treat the AI like a very eager junior developer who occasionally hallucinates import statements.

Here's what actually works in my day-to-day.

## Where the time actually goes

Before changing anything, I tracked a week. I spent roughly 40% of my time writing code that was genuinely novel, 35% on boilerplate (CRUD endpoints, DTOs, test scaffolding, config), and 25% on reading — docs, Stack Overflow, old PRs. The 35% is where AI earns its keep. The 25% reading budget barely moved, and I'll come back to that.

## My actual stack

- **Cursor** as the editor, with Claude Sonnet as the default model and GPT-4o for a second opinion on tricky reviews.
- **Aider** in the terminal for refactoring across multiple files where I want explicit diffs I can reject.
- **GitHub Copilot** still enabled in VS Code for the rare case I fall back.
- **Perplexity** (with citations on) for "what's the idiomatic way to do X in library Y" questions, never for code generation.

The single biggest win wasn't any one tool. It was a habit: I write a comment block describing the function signature and edge cases *before* I let the model generate the body. The quality difference is enormous — I'd estimate 3x fewer broken outputs.

## The workflow that stuck

1. I write the interface and a handful of test cases by hand.
2. I describe the implementation contract in a comment: inputs, outputs, error conditions, what *not* to do.
3. I let the model fill in the body.
4. I run the tests. If green, I read the diff line by line. If red, I fix it myself rather than re-prompting — re-prompting tends to produce a different wrong answer.
5. I ask for a review pass: "list anything that could throw unexpectedly." This catches maybe one real issue per five calls, which is worth it.

Step 4 is the part most people skip, and it's where the regressions live. I've caught a model happily writing `JSON.parse` without a try/catch on a path where the input comes from a user. Tests passed because the test data was clean. Production wouldn't have.

## The 25% reading problem

AI didn't shrink my reading time. If anything it grew slightly, because generated code that *looks* right still needs verification. I now spend more time reading my own diffs. The net is still positive because generation got cheap — but the "AI writes the code and I just ship it" fantasy is not how it plays out for me. I review more carefully now, not less.

## Honest limitation

Here's the trade-off I haven't solved: AI makes me worse at remembering APIs. I used to know the `fs` module signatures cold. Now I reach for the model for things I once just typed. When I'm offline — plane, bad connection, a restricted environment — I'm noticeably slower than I was two years ago. That's a real cost and I don't have a fix beyond occasionally doing a feature by hand to keep the muscle memory alive.

## What I'd tell someone starting out

Don't optimize for "most code generated." Optimize for "fewest lines I have to trust without understanding." Write the tests first, constrain the prompt, read every diff. The speed comes from removing friction on the boring 35%, not from skipping judgment.

If you want one concrete experiment: pick one boring endpoint this week. Write the tests and the contract comment yourself. Let the model fill the body. Time it versus last time. Then deliberately introduce a malformed input and see if your tests catch what the model didn't think about. That last part is the lesson.
