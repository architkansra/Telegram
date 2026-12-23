# Developer productivity with AI

# I Stopped Measuring AI Productivity in Lines of Code and Started Measuring It in Decisions

For about two years I chased the wrong metric. Every time I integrated an AI tool into my workflow, I'd count how many lines it generated, how many files it touched, how fast the PR got merged. The numbers looked impressive. My actual stress level did not drop, and the bugs I shipped did not decrease.

What changed was a shift in what I asked the tools to do. Instead of "write this feature," I started asking "help me decide whether to write this feature." That single reframe did more for my throughput than any autocomplete ever did.

## Where AI Actually Saves Me Time

Not everywhere. In four specific places:

1. **Triage, not implementation.** When a bug report lands, I paste the stack trace and the relevant file into a chat model and ask for three plausible root causes ranked by likelihood. I still verify each one, but I skip the 20 minutes of staring. Roughly half the time the first hypothesis is right.
2. **Test scaffolding.** I don't let AI write my assertions, but I do let it generate the boilerplate: describe blocks, fixture setup, edge-case enumerations. I go from "empty test file" to "reviewing 15 cases" in two minutes. The review is where the value is.
3. **Refactor narration.** Before a big rename or extraction, I ask the model to describe what will break and what won't, file by file. It's wrong about 30% of the time, but the act of reading its prediction forces me to think about boundaries I would have skipped.
4. **Documentation for future-me.** I write a rough paragraph of what a function does; the model expands it into docstrings. Then I delete half of what it wrote because it's noise. Net time saved: small but real, and it compounds.

## A Workflow I Actually Use

When I pick up a ticket, I run a fixed sequence. It takes about fifteen minutes and prevents the "AI generated a pile of code I don't understand" trap.

1. **Write the constraint in plain English first.** One paragraph: what must be true when this is done, what must not change. No code yet.
2. **Ask for an approach, not code.** I prompt with the constraint plus the relevant interfaces. I want a paragraph and maybe a sketch. If it proposes an approach I dislike, I argue with it in the chat until one of us concedes. This is the cheapest iteration in the whole process.
3. **Generate a skeleton only.** Signatures, types, empty function bodies. Review that skeleton like a design doc. If the structure is wrong, nothing downstream saves you.
4. **Fill one function at a time, with tests in front.** I write the test expectation myself, then ask the model to make it pass. This keeps the AI honest about behavior, not just syntax.
5. **Do a manual diff review last.** I read every changed line. If I can't explain a line, I delete it or rewrite it. No exceptions.

Steps four and five are where most people skip, and skipping them is exactly how you ship code you don't own.

## Tools I Reach For

I won't rank them because the landscape shifts and rankings rot. What I will say is that I split tools by job:

- **Inline completion** for mechanical, low-risk code: getters, mappings, repetitive switch cases. High acceptance rate, low cognitive load.
- **Chat-based models** for reasoning tasks: design discussion, debugging hypotheses, explaining unfamiliar code in a dependency I didn't write.
- **Agent-style tools** only for tasks with a clear, verifiable end state and a tight scope. I do not let them roam across a whole repo unsupervised. Every time I have, I spent the next hour reverting.

The specific product matters less than the habit of matching the tool to the risk level of the task.

## The Honest Trade-off

AI assistance raises my ceiling and lowers my floor at the same time. On good days I ship work that would have taken me twice as long, and it's genuinely better because I spent the saved time on design. On bad days I accept a suggestion I didn't fully read, and I pay for it in a debugging session that costs more than the time I saved. The asymmetry matters: the wins are small and frequent, the losses are large and occasional. Net positive only if I'm disciplined about review.

The discipline is the product. The tool is just a very fast intern who never gets tired and never gets careful unless I make them.
