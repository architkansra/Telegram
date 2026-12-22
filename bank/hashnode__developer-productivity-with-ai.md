# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I have been writing production code long enough to remember when Stack Overflow was the only copilot I had. When AI coding assistants started showing up in my editor, I was skeptical. I tried one for a weekend, watched it confidently invent an API that did not exist, and closed the tab. Then I tried again, more deliberately, and found a workflow that genuinely saves me roughly six hours a week. This is that workflow, with the parts that actually work and the part that still bites me.

## Where AI Earns Its Keep

I do not use AI to "write my app." I use it for the work I find tedious and predictable, where being slightly wrong is cheap and fast to catch.

**Boilerplate and scaffolding.** Starting a new feature used to mean twenty minutes of creating files, wiring imports, and setting up types. Now I describe the shape of the feature in a comment block, let the assistant fill in the skeleton, and spend my attention on the logic. A typical REST endpoint with validation, error handling, and a test stub goes from about twenty-five minutes to about eight. The assistant is wrong roughly one in four times on the details, but the skeleton is right often enough that editing beats typing.

**Tests I would have skipped.** I have a bad habit of writing happy-path tests and stopping. I now paste a function into the assistant and ask for edge cases: null inputs, boundary values, concurrency. It suggests cases I would not have thought of, like an empty array where I assumed non-empty. I still verify each one, but the prompt "what could break this" has become a standing step before I commit.

**Refactoring with a clear target.** "Extract this into a pure function," "convert these callbacks to async/await," "rename consistently across this module." These are bounded, well-defined transformations, and the assistant handles them reliably. I review the diff the same way I would review a junior developer's PR: line by line, with suspicion on anything touching shared state.

**Explaining unfamiliar code.** When I inherit a module written by someone who left, I paste a function and ask what it does and what it assumes. The explanations are sometimes confidently wrong about intent, but they are almost always right about mechanics, which is enough to get me oriented.

## Where It Wastes My Time

The failure mode I hit most often is the confident hallucination. The assistant will import a library method that sounds real, reference a config option that almost exists, or write a test that passes because it mocks the thing it is supposed to be testing. The code looks plausible, which is exactly the danger. I have learned to treat generated code the way I treat code from a smart intern: useful, fast, and never merged without running.

The second waste is context drift. In a long session, the assistant forgets constraints I stated earlier. I now restate the invariants at the top of every prompt: "No new dependencies. Keep the public API unchanged. Error handling follows the pattern in auth.ts." Three lines of context prevents a lot of rework.

## The Workflow I Actually Use

1. Write the interface or type signature by hand. This is the part that requires thinking, and outsourcing it is how you end up with a design you do not understand.
2. Ask the assistant to implement the body against that signature.
3. Run the tests. If they pass, read the diff anyway.
4. Ask for edge-case tests, run them, fix failures manually.
5. Ask for a refactor to reduce duplication, then review again.

That loop takes about half the time of doing it all by hand, and I understand the result better than if I had accepted a full generated file.

## Honest Limitation

Here is the trade-off I have not resolved: the more I lean on AI for the routine work, the less practiced I am at writing it. I can feel my fingers getting slower on boilerplate I used to type in my sleep. That is not catastrophic, but it means the productivity gain is partly borrowed from a skill I am letting atrophy. My compromise is one "manual day" a week where I write without assistance, just to keep the muscle memory honest. It is slower and less pleasant, and I think it is worth it.

## The Short Version

Use AI for scaffolding, tests, bounded refactors, and reading unfamiliar code. Never trust it on details, always run the result, and restate your constraints every prompt. The gain is real, roughly half the time on routine work, but only if you stay the one making the decisions. The moment you stop reviewing, you are not faster; you are just wrong more quickly.
