# Developer productivity with AI

# How I Ship 30% More Code With AI Without Losing My Edge

I write backend services for a living, and for the last two years my throughput has gone up roughly a third without working longer hours. The change wasn't a new framework or a better editor. It was learning where AI actually helps and, more importantly, where it quietly makes me worse.

Here is the system I settled on after burning through a few bad habits.

## Where AI Earns Its Keep

**Boilerplate and scaffolding.** Generating a CRUD endpoint, a migration, a test fixture, or a DTO from a schema is pure toil. I feed the existing pattern to the model and ask for the next instance. With Cursor or Copilot, this turns a 20-minute typing task into a 30-second review. The key word is *review*: I read every generated line before committing.

**Test generation.** I write the implementation, then ask the model to propose edge cases I might have missed. I throw away half of them, keep the two or three that are genuinely surprising, and write the assertions myself. This single habit has caught more off-by-one errors than any linter.

**Refactoring with a safety net.** Renaming across a module, extracting a helper, or converting a callback chain to async/await are mechanical and error-prone. AI handles the mechanical part; my tests handle the correctness. I never let it touch logic I cannot easily verify.

**Documentation drafts.** I write the docstring skeleton and let the model fill in parameter descriptions and examples. I then cut anything that sounds vague. A two-paragraph README section becomes a 90-second task instead of a 10-minute chore.

## Where It Quietly Hurts

The dangerous case is novel design. When I let a model propose an architecture I do not already understand, I ship code I cannot debug. I have done this twice. Both times the system worked in tests and failed under load in ways I could not trace, because I had not built the mental model myself.

My rule: AI may type, but it may not decide. Design, data model, and failure modes are mine. If I cannot explain the solution on a whiteboard, I do not merge it.

## My Daily Workflow

1. **Start with the interface.** I write the function signatures and types by hand. This is the contract; it forces me to think.
2. **Ask for the obvious implementation.** I prompt with the signatures and a short example. I accept it as a draft, never as final.
3. **Run the tests.** If they pass on the first try, I am suspicious. I add a property-based or fuzz test before trusting it.
4. **Ask for edge cases.** "What inputs would break this?" I cherry-pick the good ones.
5. **Refactor for clarity.** I ask the model to simplify, then I rewrite half of it myself because simplification often means deleting the wrong thing.
6. **Commit in small chunks.** Small diffs keep me honest. A 600-line AI-assisted PR is a PR I did not review.

## Concrete Numbers

On a recent feature (a webhook retry queue with exponential backoff and dead-letter handling), the pure coding time dropped from about eight hours to three. The review and testing time stayed the same at roughly two hours. Net: about five hours saved, but only because the design was already settled in my head. When I tried the same approach on a feature I had not designed, I spent the saved hours debugging instead.

## The Honest Trade-off

AI makes me faster at typing and slower at thinking if I let it. The limitation I accept: I deliberately turn the assistant off for the first 30 minutes of any new problem, while I sketch the approach. Losing that half hour costs me almost nothing; gaining it back as unearned speed costs me trust in my own code.

The practitioners who get the most out of these tools are not the ones prompting hardest. They are the ones who already know what good code looks like and use AI to get there faster.
