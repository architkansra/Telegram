# Developer productivity with AI

# How I Cut My Debugging Time in Half With AI Without Losing Understanding

I have spent more time staring at stack traces than I care to admit. For a long stretch, my debugging loop looked the same every time: read the error, grep the codebase, open three tabs, add print statements, wait for the build, repeat. It worked, but it was slow, and it wore me down.

What changed was not a new language or a new framework. It was a shift in how I used AI inside my existing workflow. I did not hand my codebase to an agent and hope for the best. I added AI at three specific points where I was already losing time, and I kept the final judgment in my own hands.

## The Three Points Where AI Actually Helps Me

### 1. Turning a Vague Error Into a Concrete Hypothesis

Before AI, a message like `Cannot read properties of undefined (reading 'map')` sent me hunting through five files. Now I paste the error and the relevant component into the chat and ask for the three most likely causes, ranked by probability. I am not asking for a fix. I am asking for a ranked list of hypotheses.

That single change removed the guesswork. Instead of reading code top to bottom, I test the top hypothesis first. On average, the real cause is in the top two guesses. I still verify by reading the code myself, but I stop wandering.

### 2. Generating the Minimal Reproduction

This is the step I used to skip, and skipping it cost me hours. I now ask AI to write a minimal reproduction from the failing function and a sample input. I paste it into a scratch file, run it, and confirm the failure. Only after that do I ask for candidate fixes.

The discipline matters more than the tool. A reproduction forces the problem to be small. Small problems are solvable problems.

### 3. Reviewing My Own Diff Before I Commit

I write the fix myself. Then I paste the diff and ask three questions: Does this change the public contract? Does it handle the empty case? Is there a simpler way to express this? I treat the answers as a checklist, not as authority. Sometimes the suggestion is worse than what I wrote. Often, though, it catches an edge case I missed, especially around null inputs and off-by-one loops.

## The Tools I Actually Use

I keep this boring on purpose.

- A code-aware editor with inline completion for boilerplate and repetitive edits. I use it for rename-heavy refactors and test scaffolding.
- A chat model for reasoning, debugging hypotheses, and explaining code I did not write.
- My test runner. Everything AI proposes must pass the suite I already trust, or I do not merge it.

I do not use autonomous agents that edit files without me watching. Every change goes through my editor and my review.

## A Concrete Example

Last month I hit a bug where a report total was off by a few cents in about one of every fifty runs. The calculation touched currency conversion, rounding, and a cached rate. Tracing it by hand would have taken an afternoon.

Instead, I asked for the three most likely causes. One hypothesis was floating-point accumulation in the summation. I wrote a reproduction, confirmed it, and switched the summation to an integer cents representation. The fix was twelve lines. The review took ten minutes. The bug stopped recurring.

The AI did not write the fix. It pointed me at the right suspect, and I did the rest.

## The Honest Limitation

AI is confident even when it is wrong. It will invent an API method that does not exist, suggest a library version that was never released, and present all of it with the same calm tone. If I merge without running tests and reading the diff, I ship bugs faster than before.

My rule is simple: AI proposes, I dispose, and the test suite is the final judge. That one habit is the difference between a real productivity gain and a faster way to break production.

## What I Would Tell a Younger Me

Do not optimize for typing speed. Optimize for clarity of thought. AI makes writing code cheap, which means the scarce skill is knowing what code should do and whether it actually does it. Spend the time you save on tests, on naming, and on understanding the system. The tools will keep getting better. The judgment is yours to build.
