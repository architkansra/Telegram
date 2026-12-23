# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Losing My Mind

I've been writing software for over a decade, and for the last couple of years I've leaned on AI assistants daily. Not as a novelty, but as a tool I treat like a very fast junior developer who never gets tired and occasionally hallucinates imports. Used well, it's the single biggest productivity multiplier I've found. Used badly, it's a confident liar that wastes your afternoon.

This is the setup that actually stuck for me.

## The Tools I Keep in My Workflow

I don't use one tool for everything. Different jobs, different models.

- **Cursor** for in-editor flow. Tab completion plus chat with repo context. I keep it on the default model for completions and switch to a stronger model for multi-file refactors.
- **Claude** for architecture discussions and code review. Long context window, good at "here's my diff, what did I miss."
- **GitHub Copilot** still earns its place for boilerplate: test scaffolding, CRUD endpoints, config files.
- **Aider** or **Continue** when I'm working in a terminal-heavy flow or want git-aware edits without leaving the shell.

I tried running everything through one tool and it always broke down somewhere. The honest answer is that no single assistant is best at all four tasks: completion, chat, review, and refactor.

## My Daily Loop

Here's the actual routine, not the aspirational one.

**Morning, first 30 minutes: planning, no code.** I write the task in plain English into a doc. Then I paste it into Claude and ask: "What are the three riskiest assumptions in this plan?" I fix those before touching the keyboard. This alone saved me from two week-long detours last quarter.

**Implementation: small prompts, tight scope.** Instead of "build the auth system," I ask for one function at a time with its tests. Prompt shape I use:

```
Context: [paste relevant file]
Task: implement validateToken(token: string): { userId: string } | null
Constraints: no external deps, throw on malformed JWT, return null on expired
Tests: include 3 edge cases
```

Vague prompts get vague code. The constraints line is the most important part.

**Review: AI reviews my diff, I review the AI.** Before opening a PR, I pipe `git diff` into a review prompt: "Find bugs, security issues, and naming inconsistencies. Be harsh." Then I read every suggestion critically. Maybe one in three is actually useful. That's fine. It's a second pair of eyes that costs nothing.

**End of day: summarize.** I ask the assistant to write a 3-line summary of what I shipped and what's blocked. Goes in my standup doc. Done in 20 seconds.

## The Numbers I Actually See

Rough, unscientific, personal:

- Boilerplate and tests: **~60% faster**. This is where AI shines unambiguously.
- Business logic with domain rules: **~20% faster**, mostly from catching typos and missing cases.
- Debugging gnarly race conditions: **sometimes slower**. The assistant confidently suggests the wrong fix and I lose 40 minutes chasing it.
- Overall throughput on a typical feature: maybe **1.4x**, not the 10x marketing claims.

The honest framing: AI removes friction, it doesn't replace judgment. The ceiling on my output is still my understanding of the system.

## Prompts I Reuse

A few that earned a permanent spot in my snippets:

**The rubber-duck prompt:**
> "I'm going to explain a bug. Don't solve it. Ask me questions until I find it myself."

This works shockingly well. It forces me to articulate assumptions, and the AI's questions surface the thing I was skipping.

**The refactor prompt:**
> "Refactor this to be testable. Don't change behavior. Show me the diff and list any behavior changes you made."

The "list behavior changes" line is the safety net. If the assistant can't prove equivalence, I don't merge.

**The "explain this codebase" prompt:**
> "Given this file tree and README, explain the data flow for [feature] in 5 bullets. Flag anything ambiguous."

Great for onboarding onto unfamiliar repos. I still verify against actual code, but it's a 10-minute head start instead of a 2-hour one.

## Where It Bites Me

One real limitation, and I want to be direct about it: **AI is terrible at knowing what it doesn't know.** It will import a function that doesn't exist, call an API with the wrong arity, or assert that a library supports a feature it doesn't. The code compiles in the chat window and fails in CI.

My rule: never merge AI-generated code I haven't run. I keep a checklist:

1. Does it compile?
2. Do the tests pass, including ones I wrote myself?
3. Did I read every line, not just the diff summary?
4. Are there new dependencies I didn't ask for?

If any answer is no, it doesn't ship. This is the tax. Pay it or pay worse later.

A second smaller issue: context rot. In long sessions, the assistant starts contradicting its earlier answers. When a conversation gets past ~15 turns on a complex topic, I start a fresh chat and paste a one-paragraph summary of decisions so far. Quality jumps immediately.

## What I Stopped Doing

- Letting AI write commit messages without review. It loves the word "refactor."
- Asking for full features in one shot. The output is 80% right and 100% hard to review.
- Trusting generated SQL. Always run `EXPLAIN` and check the plan.
- Pair-programming with AI on code I don't understand. It amplifies my confusion faster than it resolves it.

## The Honest Takeaway

AI didn't make me a 10x developer. It made me a 1.4x developer who is less tired at 5pm, and that compounds. The biggest win isn't writing code faster; it's spending less cognitive load on the boring parts so I have more left for the hard parts.

If you're starting out: pick one tool, use it for one task (I'd suggest tests), get comfortable with its failure modes, then expand. Trying to AI
