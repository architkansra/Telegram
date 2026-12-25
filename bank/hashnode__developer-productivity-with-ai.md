# Developer productivity with AI

# How I Actually Use AI to Ship Code 3x Faster (Without Losing My Mind)

I've been a software engineer for eight years, and for the last two, AI has been baked into my daily workflow. Not as a novelty. As a tool I reach for dozens of times a day. My pull request throughput went from roughly 4 PRs a week to 12, and I didn't work longer hours. I just stopped spending time on the wrong things.

This isn't a hype piece. I'm going to walk you through exactly what I use, how I use it, and where it still lets me down.

## The Setup That Actually Stuck

I've tried every AI coding tool that's crossed my radar. Most of them I uninstalled within a week. Here's what survived:

- **Cursor** as my primary editor, with Claude as the underlying model. I switched from VS Code to Cursor about six months ago and the inline diff generation alone saved me from context-switching between my editor and a chat window.
- **GitHub Copilot** as a secondary, for autocomplete in files where I want speed over depth. It's better at finishing lines than generating whole functions.
- **Claude (web)** for architecture questions, debugging sessions, and writing test suites. I paste entire files in. The 200k context window means I can drop a 1,200-line module and ask "where is this leaking memory?" and get a real answer.
- **Aider** for small, scoped refactors where I want every change tracked as a git commit. It's slower than Cursor but the audit trail is worth it for production code.

My rule: one tool per task type. No juggling.

## The Workflow That Changed My Output

Here's the sequence I run on every feature now:

**1. Skeleton first, AI second.** I write the function signatures, the types, the interfaces. Maybe 30 lines. Then I ask the AI to implement the bodies. This matters because AI is terrible at architectural decisions but excellent at filling in well-defined boxes. When I let it design the structure, I spend twice as long untangling its choices.

**2. Prompt with constraints, not vibes.** Bad prompt: "Write a function that validates email." Good prompt: "Write a TypeScript function `validateEmail(input: string): {valid: boolean, reason?: string}` that rejects disposable domains using the list at `./disposable-domains.json`, returns a reason string for each failure mode, and handles null/undefined by returning `{valid: false, reason: 'null_input'}`." The second one gets me working code on the first try. The first one gets me a 40-line function I have to rewrite.

**3. Review like it's a junior dev's PR.** I read every line. I've caught hallucinated method names, wrong edge-case handling, and once an entire SQL injection. AI code looks confident. Confidence is not correctness.

**4. Tests before merge, always.** I have the AI write the tests too, but I write the test *cases* first as comments. "Should reject emails with consecutive dots. Should accept plus-addressing." Then I ask for implementation. This catches the cases the AI would otherwise skip.

## Where the Time Actually Goes

Before AI, my week looked roughly like this:

- 40% writing code
- 30% reading docs and Stack Overflow
- 20% debugging
- 10% meetings

Now:

- 55% writing code (but faster, because the AI handles boilerplate)
- 15% reading docs (AI summarizes, I verify)
- 15% debugging (less time, but harder bugs remain)
- 15% reviewing AI output and prompt iteration

The debugging number barely dropped. That's the part nobody talks about. AI doesn't reduce debugging time much — it shifts it. You debug the AI's mistakes instead of your own, and AI mistakes are harder to spot because they look plausible.

## The Honest Limitation

Here's my one trade-off, and it's a real one: **I've gotten worse at writing code from memory.**

Six months ago I could write a debounce function from scratch in 30 seconds. Now I pause, reach for AI, and watch it generate. My raw recall has decayed. I'm not worried about job security — system design and judgment matter more than syntax — but I've had to deliberately practice "no AI" sessions twice a week to keep the muscle intact. Thirty minutes of writing code by hand, no autocomplete, no chat. It's humbling and necessary.

If you go all-in on AI and never look back, you'll ship faster and understand less. That's the deal.

## What I'd Tell Someone Starting Tomorrow

1. Pick one tool. Learn its failure modes. Don't tool-hop.
2. Write the structure yourself. Let AI fill the boxes.
3. Prompt with constraints, inputs, and expected outputs — never with vibes.
4. Review every line like a PR from someone you don't fully trust.
5. Write tests, or at least test cases as comments, before you accept AI code.
6. Keep a no-AI practice session weekly. Protect the skill underneath the tool.

The gains are real. They're also narrower than the marketing suggests. AI makes me faster at the parts of programming I was already good at. It does not make me better at the parts I'm bad at. That part is still on me.
