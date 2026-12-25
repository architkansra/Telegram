# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Losing My Mind

I've been writing production code for about eight years, and for the last two I've wired AI into almost every part of my workflow. Not in the flashy "look, I generated a whole app" way. In the boring, daily, slightly unglamorous way that actually moves tickets across a board.

Here's what worked, what didn't, and the one trade-off I keep paying for.

## The four places AI actually saves me time

**1. Reading code I didn't write.** This is the biggest one. When I join a new repo or pick up a ticket in a module I haven't touched in months, I paste the relevant file into a chat and ask three specific questions: "What is this function's contract?", "What breaks if I change the return type?", and "Where is this called from based on the imports?" I don't trust the answers blindly, but they give me a map. I went from spending an hour orienting myself to about fifteen minutes, and the questions I ask reviewers got sharper because I actually understood the neighborhood.

**2. Writing tests for existing behavior.** I write the test names and the happy path myself, then hand the function to the model and ask for edge cases. I explicitly tell it to include null inputs, empty collections, and boundary values. It usually catches two or three cases I'd have missed, especially around off-by-one logic in pagination and date ranges. I still read every generated assertion. Roughly one in five has an assertion that passes for the wrong reason.

**3. Refactoring with a safety net.** I use it for mechanical changes: renaming across files, converting callbacks to async/await, splitting a long function into smaller ones. The model is good at the structural moves and bad at taste. So I let it do the boring part, then I spend the saved time on the part that actually matters, which is whether the new shape communicates intent.

**4. Drafting commit messages and PR descriptions.** I keep a template: what changed, why, how I verified, and what I'd want a reviewer to focus on. I feed it the diff and let it fill the template. I edit heavily, but starting from a draft beats staring at a blank box. My PRs got longer in useful ways because I stopped cutting corners on descriptions.

## What I stopped using it for

**Architecture decisions.** Every time I asked "should I use X or Y," I got a confident, balanced-sounding answer that didn't account for my constraints: team size, existing infra, hiring, on-call burden. The model optimizes for plausible, not for correct. Now I write a short ADR (architecture decision record) myself, and only use AI to challenge it by asking "what's the strongest argument against this?" That inversion works better.

**Debugging production issues under pressure.** When something is on fire, I need to reason about state I haven't captured in the prompt. The model will happily invent a cause that sounds right. I've learned to keep AI out of incident calls and bring it in afterward for the postmortem draft.

**Anything touching auth, billing, or data deletion.** Non-negotiable. I review those diffs line by line with no assistance.

## The workflow I actually run

1. I write the ticket breakdown myself. Three to five sub-tasks, each small enough to verify in under thirty minutes.
2. For each sub-task, I attempt it manually first, even if I suspect AI could do it faster. This keeps my judgment calibrated.
3. I use AI for the four jobs above, then run the full test suite locally before pushing.
4. I spend the last ten minutes of every PR on a self-review using a checklist: naming, error handling, logging, backwards compatibility. AI doesn't do this for me. I do it.

## The honest trade-off

Speed is real, but it shows up unevenly. I ship more features, but my understanding of certain parts of the codebase has gotten thinner, especially in files I only ever touch through AI-assisted refactors. I can move fast in a module and still not be able to explain it in a code review without re-reading it. That's a real cost, and it compounds if I'm not careful.

My fix is crude but effective: for every feature I ship with AI help, I force myself to explain it out loud, to myself, as if teaching a junior. If I can't, the PR doesn't go up yet. It adds friction. It's worth it.

## One number that surprised me

After tracking for three months, my PRs went up about forty percent, but my review cycle time stayed flat. Reviewers didn't merge faster just because I wrote faster. The bottleneck moved downstream. That forced me to invest in better PR descriptions and smaller diffs, which helped more than the AI did.

## Tools I actually use

- A chat interface for exploration and test generation. Model matters less than prompt discipline.
- Inline completion in my editor for boilerplate. I accept maybe thirty percent of suggestions and reject the rest without thinking about it.
- A terminal assistant for git and shell commands I can't remember. `git rebase -i` surgery is where this earns its keep.

I don't use autonomous agents that write multi-file changes unsupervised. The failure mode is too expensive for my codebase.

## The takeaway

AI made me faster at the parts of my job that were never the bottleneck: typing, boilerplate, orienting. It did not make me faster at the parts that are the bottleneck: deciding what to build, understanding systems, and communicating with humans. The practitioners who get the most out of it are the ones who are honest about which category a task falls into before they start.

If you try one thing from this article, make it the test-generation workflow with explicit edge-case prompting. It's the highest-ROI, lowest-risk entry point I've found, and it's where the "did the model actually help or did it just feel like it" question has a clear, measurable answer.
