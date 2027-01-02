# Developer productivity with AI

# How I Use AI to Ship Features Faster (Without Trusting It Blindly)

I stopped treating AI as an oracle and started treating it as a very fast junior developer who never gets tired but also never gets the context right on the first try. That single shift took my average feature from roughly two days of focused work down to about a day and a half, with fewer late-night debugging sessions.

Here is the workflow I have settled into after a lot of trial and error.

## The 3-step loop I run on every ticket

**1. Design in a chat window, not in code.** Before I touch the editor, I paste the ticket description and the relevant existing code into a chat model and ask for a plan, not code. I want: data model changes, API surface, edge cases, and what tests I would write. If the plan is wrong, I correct it in seconds instead of refactoring three files.

**2. Generate code in small, reviewable chunks.** I let the editor assistant autocomplete only one function or one test at a time. Long generations look impressive but hide subtle bugs. A 15-line function I can read in 20 seconds; a 200-line generated module is a trap.

**3. Verify before I commit.** Every generated snippet gets three checks: it compiles, the tests I wrote actually fail before the change and pass after, and I read the diff line by line. The diff review is non-negotiable. It catches the confident mistakes.

## A concrete example: adding cursor pagination

Last month I added cursor-based pagination to an existing list endpoint. The naive version would have taken me about three hours. With the loop above it took just under ninety minutes.

The assistant suggested a generic `CursorPage<T>` wrapper and a `decodeCursor` helper. The wrapper was fine. The helper was subtly wrong: it assumed base64 input and our existing cursors were plain IDs. Because I reviewed the diff, I caught it, kept the wrapper, and rewrote five lines by hand. Total time saved: roughly two hours, with zero regressions.

## Where AI actually saves me time

- **Boilerplate and wiring.** DTOs, mappers, route registration, test setup. Things I have written a hundred times and could write in my sleep, but still take fifteen minutes each.
- **Explaining unfamiliar code.** "What does this regex do, line by line?" is a legitimate use. I paste it and get a breakdown faster than reading docs.
- **Refactoring with a target.** "Rename this concept across these files, keeping behavior identical." I verify with the test suite, but the mechanical rename is done in seconds.
- **Drafting tests.** I let it generate the happy path and two edge cases, then I add the ones it missed. Coverage goes up; I still own the assertions.

## The honest limitation

AI is confidently wrong about APIs, especially version-specific ones. It will invent a method on a library that does not exist, use a deprecated flag as if current, or assume a default that your version changed three releases ago. The cost is not the bad code itself; it is the ten minutes you spend trusting it before you realize the test failure is not your fault.

My mitigation is boring: pin versions in the prompt, paste the actual signature from the docs, and never let it touch dependency files without a manual read. I also keep a running note of "things the assistant got wrong this month" so I stop falling for the same hallucination twice.

## Rules I follow

1. AI writes first drafts; I write the final version.
2. No generated code merges without a human-reviewed diff.
3. Tests are mine. I may accept suggested test cases, but I write and own the assertions.
4. If I cannot explain a generated line, it does not ship.
5. Speed is a metric, not a goal. A feature that ships in one day but breaks in production costs more than one that ships in two.

## Closing

The productivity gain is real, but it is not automatic. The developers who get the most out of these tools are the ones who stay skeptical: they use AI to compress the boring parts and spend the saved time on the parts that actually require judgment. If you try this loop for two weeks and track your own cycle time, you will know pretty quickly whether it fits your codebase. It fit mine.
