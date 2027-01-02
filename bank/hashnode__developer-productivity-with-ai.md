# Developer productivity with AI

# How AI Changed My Day-to-Day Coding (For Better and Worse)

I used to spend entire afternoons wiring up CRUD endpoints, writing migration scripts, and chasing down why a type error wouldn't compile. The work wasn't hard, but it was repetitive, and it drained the energy I needed for the parts of the job that actually matter: architecture, performance, and talking to users. These days a meaningful chunk of that typing is handled by AI tools, and I want to walk through exactly how I use them, what numbers I've seen, and where they've quietly cost me time.

## The Tools I Actually Reach For

My setup is boring and deliberate. I run Cursor as my editor with Claude Sonnet as the default model for multi-file edits, and GitHub Copilot inline for single-line completions while I'm typing. For anything that needs to run in a terminal (scaffolding a project, bulk refactors, generating test fixtures), I use Claude Code from the CLI. I keep all three because they're good at different shapes of work: Copilot for micro-completions, Cursor for scoped refactors across three to five files, Claude Code for anything that touches a dozen files or runs shell commands.

I stopped trying to make one tool do everything. The friction of switching is smaller than the friction of fighting a tool outside its sweet spot.

## Where I See Real Gains

The biggest win isn't generating new features from scratch. It's removing the boring middle of a task. A concrete example: adding a new field to a model used to mean editing the migration, the ORM model, the serializer, the validator, the API docs, and two test files. That's maybe forty minutes of mechanical work. With Cursor, I select the relevant files, describe the field and its constraints in one sentence, review the diff, and run the test suite. The whole thing lands in under ten minutes, and most of that is waiting for tests.

Three places where this consistently pays off:

1. **Test scaffolding.** I ask for edge cases I might miss (empty arrays, null values, unicode in string fields). The model is good at exhausting inputs; I'm good at deciding which ones matter.
2. **Boilerplate integration glue.** Webhook handlers, retry wrappers, logging middleware. Code that follows a pattern I already own but don't want to retype.
3. **Explaining unfamiliar code.** Pointing at a function and asking "what invariants does this assume?" is faster than reading it cold, and it catches assumptions I'd otherwise learn the hard way.

On the numbers side, I tracked this informally for a while: tasks I estimated at a half day were landing in two to three hours, and the difference was almost entirely typing and context-switching, not thinking. I'd call it a 30-40% reduction on mechanical work, and close to zero on genuinely novel design.

## My Actual Workflow (Steps I Follow Every Time)

1. Write the intent in a comment or a short prompt before touching code. One or two sentences, including constraints ("must not break the public API", "idempotent on retry").
2. Let the tool generate a first pass across the scoped files.
3. Read the diff line by line. This is non-negotiable. I've caught hallucinated method names, wrong import paths, and a swallowed exception that would have hidden failures.
4. Run the full test suite, not just the changed tests. AI edits love to break something three files away.
5. Commit in small chunks with messages that state what I verified, not what the tool did.

The review step is where most of the value lives. Generation is cheap; judgment is the job.

## Where It Slows Me Down (The Honest Part)

Two failure modes keep showing up.

First, the tools are confident about APIs that don't exist. I've had generated code reference methods that sound plausible and aren't there, and the only way to know is to run it. This is worse than a compiler error because it looks right on the screen.

Second, over-reliance creeps in. On a recent refactor I accepted a generated abstraction that worked but was harder to reason about than what I'd have written by hand. It passed review, passed tests, and cost me an hour two weeks later when I had to change it. The tool optimized for "makes tests green," not "reads well in six months."

The trade-off I've settled on: I let AI handle the scaffolding and the mechanical edits, and I keep the design decisions, the naming, and the final review entirely mine. When I break that rule to save five minutes, I usually pay for it later.

## A Few Things That Made It Click

- Give the model the actual types and interfaces, not a description of them. Paste the code, don't summarize.
- Ask for the smallest change that works, then iterate. Big one-shot prompts produce big one-shot diffs that are painful to review.
- Tell it what not to do. "Don't add new dependencies" and "don't change the public signature" are as important as the task itself.
- Keep a running note of prompts that worked for your codebase. Half of what I do is reusing patterns I've already tuned.

## Closing

AI didn't make me a better programmer.
