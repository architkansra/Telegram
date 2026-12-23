# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing the Plot)

I used to treat AI coding assistants like a smarter autocomplete. That mental model wasted months of potential. The shift happened when I stopped asking the model to write code and started asking it to hold context while I wrote code. The difference is night and day, and it's the reason my sprint velocity roughly doubled without me working longer hours.

Here is the setup, the workflow, and the one trade-off I've accepted.

## The Setup That Stuck

I run three tools, each with a narrow job:

- **Cursor** for inline edits and refactors inside the file I'm looking at. The composer is fine, but the real value is selection-based edits: highlight a function, describe the change, accept or reject the diff.
- **Claude (via the CLI or API)** for anything that needs more than one file of context: designing a module, writing a migration, reviewing a PR-sized diff.
- **Aider** for terminal-driven, git-aware edits when I want every change committed with a message I can read later.

I don't use one tool for everything. Switching costs me about ten seconds and saves me from the failure mode where a model confidently edits the wrong file because it lost track of the tree.

## The Workflow: Plan, Then Code, Then Verify

**1. Plan in plain text first.** Before touching the editor, I write a short spec: inputs, outputs, error cases, and the one tricky part. Then I paste it into Claude and ask for a critique, not code. "What am I missing? What will break under load?" This takes five minutes and has caught more bugs than any linter.

**2. Generate the skeleton, type the logic.** I let the model produce interfaces, types, boilerplate, and test stubs. I write the actual business logic myself. This is the counterintuitive part: the model is fastest where I'm most replaceable, and slowest where mistakes are expensive. Handing it the core algorithm usually means I spend longer debugging than I would have spent writing it.

**3. Ask for tests after the code exists.** Generated tests written alongside the code tend to mirror the implementation's assumptions, including its bugs. Writing tests after gives them a chance to disagree with the code. I'll prompt with the function and ask for edge cases I haven't considered, then run them and watch which ones fail.

**4. Review every diff like a junior's PR.** I read line by line. If I can't explain a change in one sentence, I reject it. This is the discipline that separates real speed from borrowed speed.

## Numbers From My Own Work

On a typical feature ticket:

- Boilerplate and types: ~15 minutes saved
- First-draft test suite: ~20 minutes saved
- Debugging model-generated logic errors: ~10 minutes added back

Net: roughly 25 minutes per ticket, and the saved time compounds across a sprint. Across a month of feature work, that's about a day of capacity I didn't have before.

## The Honest Limitation

Here's the trade-off I've accepted: my debugging reflexes are slower than they were. When the model hands me a working function, I understand it less deeply than if I had written it. I've mitigated this by keeping the core paths hand-written and using AI only at the edges, but I won't pretend the atrophy isn't real. If I had to debug a production incident with no model access, I'd be slower than I was two years ago.

The fix I've found: once a week, I solve a problem with no assistance. A small script, a tricky query, a bug in a side project. It keeps the muscle intact.

## The Rule I Actually Follow

AI is a multiplier on clarity. If my understanding of the problem is sharp, it compresses the boring parts. If my understanding is fuzzy, it compresses my confusion into code that looks right and isn't. The tool didn't change what makes a good engineer. It just made the gap between good and bad engineers faster to cross in both directions.
