# Developer productivity with AI

# How I Cut My PR Cycle Time in Half With AI (Without Shipping Worse Code)

I've been writing production code for over a decade, and for most of that time my bottleneck wasn't typing speed. It was context switching: reading unfamiliar code, writing boilerplate tests, drafting PR descriptions, and digging through logs. None of that requires deep thinking, but it all consumes the same mental energy as the hard parts.

About a year ago I started treating AI as a pair programmer rather than a code generator. The difference matters. A code generator writes code you accept. A pair programmer proposes, you review, and you own the result. That shift is what actually moved my metrics.

Here's the concrete setup and the numbers behind it.

## The stack I actually use

I keep it boring on purpose. Three tools cover 90% of my workflow:

1. **Cursor** as my editor, with the codebase indexed so the model has full repo context. Generic chat without repo context gives you generic answers; indexed context gives you answers that reference your actual modules, conventions, and existing patterns.
2. **Aider** for terminal-based refactors across multiple files. It's slower than Cursor for single-file edits but better when I'm renaming a concept across 40 files and want a diff I can review before applying.
3. **GitHub Copilot** in my IDE as the fast autocomplete layer for the repetitive stuff: import statements, test fixtures, docstrings, type annotations.

I don't use five tools. I tried that phase. Tool fatigue is real, and the switching cost ate the time I was saving.

## The workflow that changed my cycle time

My before: average PR from first commit to merge was about 2.5 days. Most of that was waiting — waiting for me to finish tests, waiting for me to write the description, waiting for review feedback, waiting for me to address it.

After building a habit around a specific sequence, I got it to roughly 1.1 days. Here's the sequence:

**Step 1: I write the skeleton by hand.** Function signatures, module boundaries, the public API. This is where design happens and I don't want a model making those calls. Takes 15-30 minutes. Always.

**Step 2: I hand the skeleton to the model with a specific prompt.** Something like: "Implement `calculateInvoiceTotal` following the pattern in `billing/legacy_invoice.py`. Match the error handling style. Add type hints. Do not change the function signatures." The constraint "do not change the signatures" is the most important line. Without it, models happily rewrite your API.

**Step 3: I review the diff like a junior's PR.** Line by line. This is non-negotiable and it's where most people lose the benefit — they accept diffs they haven't read. I reject roughly 30% of the generated code on first pass. Common rejects: over-engineered abstractions, missing edge cases on null inputs, tests that assert implementation details instead of behavior.

**Step 4: Tests are generated, then rewritten.** I ask the model to draft tests, then I rewrite the assertions to test behavior I actually care about. The model is good at scaffolding (setup, teardown, fixtures) and bad at knowing what's worth testing. Splitting the work this way keeps both parts fast.

**Step 5: The PR description is drafted by AI, edited by me.** The model summarizes the diff accurately but writes like a robot. I spend 3 minutes editing it into something a human reviewer will actually read. Good descriptions cut review turnaround time because reviewers don't have to reverse-engineer intent.

**Step 6: Review comments get a first draft from AI.** When a reviewer leaves a comment, I paste it into the model with the relevant code and ask for a proposed fix. I don't apply it blindly — I use it to reduce the time I spend staring at a comment deciding what to do. About half the time the proposed fix is right and I apply it with edits. The other half, the model misunderstood the feedback and I write the fix myself, but I still saved the "what were they asking for?" parsing time.

## Where the time actually went

Breaking down the 2.5 → 1.1 day improvement:

- Test scaffolding and boilerplate: ~40% of the saving
- PR descriptions and review comment triage: ~25%
- Reading unfamiliar code in the repo (the model summarizes a module in seconds): ~20%
- The remaining 15% is harder to attribute — it's mostly fewer "stuck" moments where I'd previously rabbit-hole for an hour

Notice what's not on that list: writing the actual core logic. That part is roughly the same speed. The AI doesn't make me smarter at design; it removes the tax around it.

## The honest limitation

Here's the trade-off nobody puts in the marketing: **my code review load went up, not down.** I'm reviewing more code per day because I'm producing more. The model writes fast; I read slow. If I'm not careful, I trade "writing" fatigue for "reviewing" fatigue, and reviewing fatigue is sneakier because it feels like productivity.

The failure mode I've hit twice: accepting a plausible-looking diff that introduced a subtle bug, because I was tired and the code "looked right." Both times the bug was in error handling on a rare path. Both times it took a production incident to find.

My mitigation: I have a hard rule that any AI-assisted code touching payments, auth, or data deletion gets a second human review regardless of size. And I run the full test suite locally before pushing, not just the touched tests. That costs me about 8 minutes per PR. Cheap insurance.

## What I'd tell someone starting

Don't adopt everything at once. Pick one bottleneck — for most people it's tests or PR descriptions — and build the habit there for two weeks. Measure your cycle time before and after with actual numbers from your issue tracker, not vibes. If it doesn't move, your bottleneck is somewhere else and the tool isn't the fix.

Also: index your repo context before you do anything. A model that can't see your codebase is a model that hallucinates your codebase. That single change — going from generic chat to repo-aware chat — was worth more than every prompt engineering trick I've tried.

The AI didn't make me a 10x developer. It made the boring 60% of my job take 20% of the time, which freed up the 40% that actually needs a human. That's the realistic ceiling, and it's worth chasing.
