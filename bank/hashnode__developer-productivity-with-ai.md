# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster Without Losing Understanding

I write code for a living, and like most engineers I spent a long time pretending I did not need help. Then I tried using AI seriously for two months, kept a log of where it helped and where it lied, and cut my feature cycle time from roughly two days to about twelve hours. That is not magic. It is workflow.

Here is what actually works for me.

## The setup

I run three tools, each with a specific job:

- **GitHub Copilot** inside VS Code for inline completion while typing. Acceptance rate sits around 30%. Anything lower and I disable it for that language.
- **Cursor** for multi-file edits and refactors. I use it when a change touches more than one module.
- **Claude** in a browser tab for design discussion, test generation, and reviewing diffs before I open a PR. I paste the diff, not the whole repo.

I do not use AI for architecture decisions. It is good at generating code inside a decided shape. It is bad at deciding the shape.

## The workflow

**1. Write the test first, then ask for the implementation.**

I write a failing test by hand, including the exact function signature I want. Then I feed the test plus the module skeleton to the model and ask for the implementation that makes it pass. This cuts hallucinated APIs dramatically, because the test pins the contract.

**2. Constrain the diff.**

Every AI request is scoped to a single function or a single file. "Refactor this whole service" produces garbage. "Extract this validation block into a function named `validatePayload` that returns a typed result" produces something reviewable.

**3. Treat output like a junior engineer's PR.**

I read every line. I run the tests. I check edge cases the model ignored: null inputs, empty arrays, unicode in strings, timezone boundaries. The model is fast and confident and occasionally wrong in ways that look plausible. That last property is the dangerous one.

**4. Keep a personal prompt library.**

I store about fifteen prompts in a markdown file. Examples: "Generate property-based tests for this function using fast-check", "Find the bug in this stack trace, do not rewrite, only diagnose", "Convert this callback chain to async/await preserving error handling". Reusing prompts removes the friction of phrasing the same request repeatedly.

**5. Measure, not feel.**

I track three numbers weekly: PR cycle time, number of review comments, and escaped defects. AI moved the first two in the right direction. The third did not move until I added step 3 discipline. Numbers kept me honest about whether I was actually faster or just producing more code.

## Where it falls apart

The limitation I keep hitting is **cognitive debt**. When I accept a block of code I did not write, I understand it less deeply. Six weeks later, debugging a subtle bug in that code takes longer than if I had written it myself. I now force a rule: if I cannot explain a function in one sentence without reading it, I rewrite it by hand before merging. That costs time on the day I merge and saves time on the day it breaks.

The second problem is dependency invention. Models happily import packages that do not exist or use APIs from older versions. A quick `npm install` or compilation check catches most of it, but only if I actually run the check instead of trusting the output.

## The honest summary

AI did not make me a better engineer. It made me a faster typist and a faster reader of my own future code, once I added review discipline. Without that discipline, it makes me a faster producer of bugs. The tool is not the productivity gain. The workflow around the tool is.
