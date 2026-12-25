# Developer productivity with AI

# I Measured My AI Pair-Programming Gains for 90 Days — Here's What Actually Moved the Needle

I've been shipping production code for a decade, and for the last three months I ran a deliberate experiment: every coding session logged, with and without AI assistance, across the same kinds of tasks. Not vibes. Timers, commit sizes, and PR review comments. The results were less dramatic than the marketing and more interesting than I expected.

## The Setup

I work on a mid-size TypeScript/Node codebase with a Postgres backend and a React frontend. About 40k lines of application code, no greenfield heroics. My toolchain during the experiment:

- GitHub Copilot in VS Code for inline completions
- Claude in a side panel for longer reasoning tasks
- Cursor for multi-file refactors (I switched between them deliberately to keep the comparison honest)
- A simple spreadsheet logging task type, estimated vs. actual time, and number of review comments on the resulting PR

I ran 142 tasks through this. Roughly half with AI assistance, half without, matched by task category.

## Where AI Actually Saved Me Time

**Boilerplate and mechanical transforms: ~60% faster.** Generating CRUD endpoints, writing zod schemas from existing types, converting between snake_case and camelCase across a file, adding error handling wrappers. These are tasks where the intent is unambiguous and the output is verifiable in seconds. Copilot inline was best here because the latency is low enough that accepting or rejecting a suggestion costs nothing.

**Writing tests for existing code: ~45% faster.** The trick was giving the model the implementation plus the test file's existing patterns. "Here's `calculateInvoice`, here's an existing test for `calculateTax`, write tests covering the three edge cases I list." It produced roughly 70% usable tests; the remaining 30% were either over-mocked or tested implementation details I had to delete. Still a net win, but I had to read every assertion.

**Debugging unfamiliar stack traces: ~30% faster.** Pasting an error with the relevant code and asking "what's the most likely cause, and what's the smallest change to test it" beat my own grep-and-read by a wide margin, mostly because it suggested the right file to look at first.

## Where It Did Not Help — And Where It Hurt

**Architecture decisions: zero measurable benefit.** Asking for "the best way to structure this" produced confident, plausible, and frequently wrong answers for my specific constraints. I stopped asking. The cost of evaluating a bad architecture suggestion is higher than just thinking.

**Large refactors spanning many files: net negative in the first attempt.** Cursor's multi-file edits saved keystrokes but introduced subtle inconsistencies — a renamed function in three of four call sites, a missed import, a type that drifted. The cleanup took longer than doing it manually with find-and-replace plus the compiler. I now use AI to draft the refactor plan as a checklist, then execute edits myself.

**Anything involving money, auth, or data deletion: I don't use it.** Not a productivity loss, a risk decision. The blast radius of a plausible-but-wrong suggestion in those paths is too high relative to the time saved.

## The Numbers

Across the 142 tasks:

- Average time reduction on "mechanical" tasks (boilerplate, tests, transforms): 52%
- Average time reduction on "reasoning" tasks (debugging, design, refactoring): 11%, with two refactors being slower
- PR review comments per AI-assisted PR: 2.3 vs. 1.7 for non-AI PRs — the gap is almost entirely "you changed behavior I didn't ask for" and "this assertion is meaningless"

That second number is the one I care about most. It means my review burden went up even when my coding time went down. Net productivity for a solo developer is still positive. For a team with a strict review culture, the math is less clear, because the reviewer's time is the bottleneck.

## The Workflow That Stuck

After the experiment, here's what survived:

1. **Inline completion for the boring 40%.** Accept, reject, move on. Never let it write a function longer than ~15 lines without me reading it.
2. **Claude for "explain this codebase to me" and "here's an error, what file first."** Short, scoped questions with the relevant snippet pasted in. Not "review my PR."
3. **A hard rule: no AI in auth, billing, deletion paths, or migrations.** I'll revisit this, but only after I have a test suite that can prove behavior equivalence.
4. **Every AI-assisted PR gets a second self-review pass** where I specifically hunt for hallucinated APIs, phantom imports, and tests that assert tautologies. This costs about 8 minutes per PR and catches something roughly one in three times.

## The Honest Limitation

The biggest cost I didn't anticipate: **erosion of my own mental model.** After three weeks of heavy Copilot use, I caught myself accepting a suggestion for a utility function I would have written differently — and then not being able to explain why my version was better. The tool didn't make me slower; it made me lazier in a way that only shows up weeks later, in a codebase I'm supposed to own. I now cap AI-assisted coding at roughly 60% of my weekly hours, and I write the tricky parts by hand on purpose. That's not a productivity optimization. It's maintenance of the skill that makes the other 40% possible.

If you try this, measure your own numbers. The 52% and 11% above are mine, on my codebase, with my habits. Yours will differ — but the *shape* probably won't: big gains on mechanical work, small or negative gains on work that requires judgment, and a hidden cost in review and skill atrophy that most productivity posts don't mention.
