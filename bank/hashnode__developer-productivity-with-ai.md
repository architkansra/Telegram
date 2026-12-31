# Developer productivity with AI

# I Spent Six Months Pair-Programming With AI: Here's What Actually Changed My Output

A year ago, I was writing roughly 400 lines of production code per day. Today, that number sits closer to 1,100 — but the more interesting change is that my bug rate dropped while my output went up. That combination is what made me stop treating AI as a novelty and start treating it as part of my workflow.

This post is about what actually worked, what didn't, and the specific setup I landed on after trying a dozen configurations.

## The Setup That Stuck

My current stack is deliberately boring:

- **Cursor** as my primary editor, with Claude 3.5 Sonnet as the model for most tasks
- **GitHub Copilot** still enabled in VS Code for the occasional legacy repo where Cursor's indexing struggles
- **Aider** running in a terminal pane for large refactors across multiple files
- **ChatGPT** (web) reserved for architecture conversations and rubber-ducking design decisions
- **A local `.cursorrules` file** in every repo with project-specific conventions

The `.cursorrules` file was the single highest-leverage change. Mine looks roughly like this:

```
- Use TypeScript strict mode. Never use `any`.
- Prefer composition over inheritance.
- All API responses go through our `ApiResponse<T>` wrapper.
- Tests use Vitest, not Jest.
- Never generate mock data that isn't explicitly marked as mock.
```

Without it, I spent 20% of my prompting time correcting style. With it, the model mostly follows house rules on the first pass.

## Where AI Genuinely Multiplied My Output

**1. Boilerplate and scaffolding.** Creating a new Express route with validation, error handling, logging, and tests used to take 45 minutes. With a decent prompt template, it's under 5 minutes. I have a snippet I paste that says "Generate a complete route for [X] following the pattern in `routes/users.ts`." That's it. The model copies the pattern reliably.

**2. Test writing.** This is where the gain was biggest. I was writing maybe 60% test coverage before. Now I'm at 85%+, and the tests are better because the AI generates edge cases I wouldn't have thought of — empty arrays, null values, boundary dates. I still review every test, but generation is 10x faster.

**3. Explaining unfamiliar code.** I inherited a 4,000-line Python data pipeline with zero documentation. Pointing the model at files one at a time and asking "what does this function do and what calls it?" saved me roughly two weeks of reading. I verified everything against the actual code, but it gave me a map.

**4. Regex and date math.** I will never write a complex regex by hand again. I describe the pattern in English, get a regex, test it, done. Same for timezone conversions. This alone probably saves me 30 minutes a day.

## Where It Slowed Me Down

**Debugging production issues.** When I paste a stack trace and ask "what's wrong," the model confidently suggests fixes that are often wrong. It hallucinates function names, invents API methods, and confidently points at the wrong file. I now treat debugging help as a starting hypothesis, not an answer. My rule: never apply an AI-suggested fix to production code without reproducing the bug locally first.

**Architecture decisions.** The model is great at generating code for a decision already made. It's terrible at making the decision. I asked it to choose between Redis and Postgres for a caching layer and got a confident, well-reasoned argument for both. It has no skin in the game. For architecture, I still whiteboard with humans.

**Code review.** I tried having AI review PRs. It catches syntax issues and missing null checks but misses logic bugs, race conditions, and security issues almost entirely. Worse, it produces enough false positives that developers start ignoring all of its comments. I stopped using it for review.

## The Numbers

Over a six-month period tracking my own output:

| Metric | Before | After |
|--------|--------|-------|
| Lines of production code/day | ~400 | ~1,100 |
| Test coverage | ~60% | ~85% |
| Time spent on boilerplate | ~15 hrs/week | ~4 hrs/week |
| Bugs reaching production/month | ~6 | ~3 |
| Time spent debugging | unchanged | unchanged |

The debugging time staying flat was the surprise. I write more code, so there's more to debug, and the AI's debugging suggestions aren't reliable enough to offset that. The bug *rate* halved, but absolute bug count stayed similar because volume doubled.

## My Actual Prompting Workflow

I don't write clever prompts. I write specific ones:

- **Bad:** "Make this function better."
- **Good:** "Refactor `calculateShipping` to handle the edge case where weight is 0. Keep the function signature identical. Don't change the return type. Add a unit test for the new case."

The pattern: state the constraint, state the scope, state what not to touch. I spend 30 seconds writing a good prompt and save 20 minutes of cleanup.

For multi-file changes, I use Aider with the `/add` command to load specific files, then describe the change in one paragraph. Aider's diff view lets me review each hunk before applying. I never accept a multi-file change blindly.

## One Honest Limitation

AI coding tools optimize for *velocity*, not *understanding*. I can ship features faster than ever, but I sometimes ship code I don't fully understand — especially in areas I'm less familiar with. I've started a practice: every Friday, I pick one AI-generated module from the week and read it line by line, no model help. If I can't explain it, I rewrite it. This has caught three genuinely confusing pieces of code in the last two months.

The tools are good enough now that the risk isn't generating bad code. The risk is generating code you stop reading.

## If You're Starting Today

Don't buy five tools. Pick one — Cursor or Copilot — and use it for two weeks on a real project before adding anything else. Write a `.cursorrules` or equivalent config file on day one. Track your own numbers for a month so you know what's actually working versus what feels productive.

The gains are real, but they're concentrated in specific parts of the workflow. Find yours.
