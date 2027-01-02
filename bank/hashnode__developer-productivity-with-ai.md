# Developer productivity with AI

# I Cut My Feature Cycle in Half With AI — Here's the Exact Workflow

My PR review queue used to sit at twelve open items most of the time. It now sits at three. Nothing about my job changed except where I spend my attention, and that shift came from treating AI like a very fast junior developer instead of a magic autocomplete.

This is the workflow I actually use, with the numbers, the tools, and the one place it still bites me.

## What I Offload (and What I Never Do)

I do not ask AI to design systems. I ask it to do the parts of coding that are expensive in keystrokes but cheap in judgment.

The offload list:

- Boilerplate: request/response DTOs, migration files, CRUD endpoints with no business logic.
- Test scaffolding: given a function signature, generate the test cases I name, then I fill in assertions.
- Refactors with a clear mechanical rule: "rename `userId` to `accountId` across this module" or "convert these callbacks to async/await."
- Docstrings and inline comments after the code is written and reviewed by me.

What I never delegate: anything touching money, auth, or data deletion. I also never let AI choose a library or a database schema. Those decisions have blast radius I am not willing to outsource.

The rule I follow is simple: if I cannot verify the output in under two minutes, I write it by hand.

## The Tool Stack

I use three tools, each with a specific job.

- **Cursor** (with Claude Sonnet as the model) for in-editor generation and refactors. I use the chat panel, not inline tab completion, because I want to read the diff before accepting.
- **Claude** in a browser tab for architecture questions and for reviewing code I paste. I treat it as a second pair of eyes, not an authority.
- **GitHub Copilot** only for test data generation — fake names, seeded arrays, sample JSON. Nothing else.

I tried using one tool for everything. It was slower. Splitting by job matters because each tool has a different failure mode, and I want to know which failure mode I am debugging when something looks wrong.

## The Workflow, Step by Step

Here is the cycle for a typical feature, with timings from my last month of work.

**1. I write the interface first.** Types, function signatures, and the public contract. No implementation. This takes 20 minutes and is the most important 20 minutes of the feature. AI cannot guess my intent; it can only fill in code that satisfies a contract I define.

**2. I prompt for the implementation in small chunks.** Not "build this feature." Instead: "Implement `calculateProration(startDate, endDate, price)` using the types above. Handle partial months by day count." I paste the relevant types. I get back 30-50 lines. I read every line before accepting.

**3. I run the tests immediately.** If there are no tests yet, I write one failing test first, then generate the implementation. The test is the spec. AI passes tests more reliably than it passes my unstated assumptions.

**4. I review the diff like a junior's PR.** I check for: hallucinated imports, off-by-one errors in loops, wrong variable shadowing, and any call to a function that does not exist. Cursor makes this easy because the diff is inline and I accept hunk by hunk, not whole files.

**5. I ask for a second opinion on edge cases.** I paste the final function into Claude and ask: "What inputs would break this?" It usually finds two or three. I add tests for those.

Timings: a feature that took me four hours now takes ninety minutes. The saving is not in typing speed. It is in not getting stuck on the boring 60% and having energy left for the 40% that actually needs my brain.

## The Honest Limitation

AI is confidently wrong about APIs. It will invent a method like `Array.prototype.groupBy` that does not exist, or call a library function with parameters that were renamed two versions ago. The code looks right. It compiles only because I have not run it yet.

My mitigation is mechanical: I never merge AI-generated code that I have not executed, and I never trust an import statement I did not verify. This costs me maybe five minutes per feature. It has caught roughly one real bug every two weeks, which is enough to keep me paranoid.

The deeper trade-off: I am faster now, but I am also more dependent on a tool I do not control. If the model changes or the pricing doubles, my workflow degrades. I keep my hand-coding skills sharp by doing one feature per sprint entirely by hand. It keeps me honest about what I actually understand versus what I have been delegating.

## What I Measure

I track three numbers in a simple spreadsheet:

- Cycle time from branch creation to merge (target: under two hours for small features).
- Number of review comments I receive (target: fewer than five; AI code tends to be verbose and attracts nitpicks).
- Bugs found in production per feature (target: zero; currently one in the last twenty features).

If cycle time drops but bug count rises, I slow down. Speed without correctness is just faster failure.

## The Takeaway

AI did not make me a better programmer. It made me a faster typist with better stamina. The judgment — what to build, how to structure it, what to test — is still mine, and it is the part that matters. The tool is only as good as the contract I hand it. Write the contract first, verify everything after, and keep one hand on the wheel at all times.

If you try this, start with the boring
