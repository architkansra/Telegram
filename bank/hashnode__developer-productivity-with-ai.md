# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Losing My Mind

I write backend services in Go and TypeScript, and for a long time I treated AI assistants as a novelty rather than a tool. That changed once I stopped asking them to "write my app" and started using them for the parts of the job that are genuinely mechanical: boilerplate, test scaffolding, and refactors I already understand.

Here is the workflow that stuck.

## Where the Time Actually Goes

Most of my coding time is not novel problem-solving. It is translating a decision I already made into syntax, wiring dependencies, and writing the boring tests that prove the boring parts work. AI is good at exactly that. It is bad at deciding what the system should do.

I keep a simple rule: I design, the model types. If I cannot describe the change in two sentences before prompting, I am not ready to prompt.

## The Workflow I Use Daily

1. **Write the contract first.** I define the function signature, the input/output types, and the error cases in a comment block. This is the spec. It takes three minutes and it is the single highest-leverage step.

2. **Generate the implementation.** I paste the contract into the assistant and ask for a complete implementation that matches it, including edge cases. I get something usable about eighty percent of the time on the first pass.

3. **Run it immediately.** I do not read the generated code line by line before running it. I run the tests. Failing tests are faster feedback than my eyes.

4. **Generate tests from the contract, not from the code.** I ask for table-driven tests covering the error cases I listed. This catches the common failure mode where the implementation and its tests agree with each other but both are wrong.

5. **Review the diff.** Only after tests pass do I read every line. I am looking for three things: invented APIs, unnecessary abstractions, and error handling that swallows context.

## Concrete Numbers From My Own Work

- A two-hundred-line CRUD handler that used to take me forty minutes now takes about twelve, mostly because I am not typing struct tags and validation branches by hand.
- My unit test coverage on new modules went from roughly sixty percent to eighty-five percent, because generating the tedious cases no longer feels like a chore.
- PR review comments on my changes dropped by about a third, since the generated code tends to be more uniform and easier for teammates to scan.

Those numbers are mine, on my codebase, with my tests. Yours will differ. The point is the direction, not the magnitude.

## Tools I Actually Use

- **Inline completion** for autocomplete-style edits: renaming, adding a field, filling a switch case. Low risk, high speed.
- **Chat-style assistant** for larger blocks: a full handler, a migration script, a refactor across one file. I always paste the surrounding context, including imports and the types involved.
- **Diff-aware review** for asking "what does this change break?" I paste the git diff and ask for concrete risks, not summaries.

I do not let the model touch the repository directly. Every change goes through my editor, my tests, and my commit. The assistant is a very fast junior who never gets tired and never gets it fully right.

## The Honest Limitation

The failure mode that bit me hardest was plausible-looking wrongness. The model once generated a retry loop that silently retried on context cancellation, which passed my happy-path tests and broke in production under load. The code read correctly. The tests were green. The bug was in the semantics.

That is the trade-off. AI raises your floor on mechanical work but does not raise your ceiling on correctness. You still own the design, the invariants, and the production behavior. If you stop reading diffs because the tests pass, you will ship bugs that are harder to find than the ones you used to write by hand.

## The Rule I Keep

Generate fast, verify slowly. The speed is in the typing. The safety is in the review. Never trade the second for the first.
