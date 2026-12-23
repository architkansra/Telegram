# Developer productivity with AI

# I Cut My Feature Delivery Time by Roughly a Third Using AI — Here's the Workflow

I've been writing production code for about a decade, and for the last couple of years I've leaned heavily on AI assistants. Not as a replacement for thinking — as a very fast junior pair programmer that never gets tired. After tracking my own tickets across two projects, my average cycle time dropped from around nine days to roughly six. This article is the actual workflow behind that number, not a hype piece.

## Where the time actually goes

Before changing anything, I wrote down where my hours went across a typical two-week sprint. Roughly:

- 25% reading existing code to understand context
- 20% writing boilerplate (tests, CRUD, glue code)
- 15% debugging
- 15% code review and refactoring
- 25% actual feature logic

AI helps most in the first two buckets and the last one. It helps almost not at all in debugging logic I don't understand yet. That distinction matters, because people who expect AI to magically fix bugs get disappointed and quit.

## The workflow I settled on

**1. Context priming before any code.** When I pick up a ticket, I paste the relevant file(s) into the assistant and ask: "Summarize how this module handles X, and list the invariants I must not break." I read the answer, but I don't trust it — I verify one or two claims against the code. This single step cut my "reading existing code" time from ~25% to ~10%.

**2. Draft the interface first, by hand.** I write the function signatures, types, and a doc comment myself. No AI yet. This forces me to think about the contract. Then I hand the signatures to the assistant: "Implement these. Match the style of the surrounding file. Do not add new dependencies."

**3. Tests before merge, generated but reviewed.** I ask for tests covering happy path, one edge case, and one error case. I always read them line by line. I've caught the assistant inventing APIs that don't exist roughly once per week. That's the trade-off: speed in generation, vigilance in review.

**4. Commit messages and PR descriptions.** Low-value, high-friction. AI drafts them from the diff. I edit for accuracy. Saves maybe 20 minutes per PR.

**5. Refactoring pass.** After the feature works, I paste the changed files and ask: "Find duplication, naming inconsistencies, and overly long functions. Suggest, don't rewrite." I apply suggestions selectively.

## Tools and what each is actually good for

I use three tools in combination, not one:

- **Inline autocomplete** (Copilot-class tools): best for boilerplate and completing lines I was about to write anyway. Acceptance rate in my usage: about 40%. The other 60% I reject or rewrite.
- **Chat-style assistant with file context**: best for explaining code, drafting implementations from signatures, generating tests. This is where most of my time savings come from.
- **A second model for review**: I run a different model over my diff before opening a PR. It catches things the first one normalized.

I don't use AI for architecture decisions. It will confidently propose a clean-looking structure that violates constraints it doesn't know about — deployment limits, team conventions, legacy data shapes. Those decisions stay mine.

## Honest numbers

Over 40 tickets tracked (roughly two quarters of work):

- Cycle time: 9.2 days → 6.1 days average
- Lines of code per ticket: roughly unchanged. I'm not shipping more code; I'm shipping the same code faster.
- Bug rate in first week after merge: slightly up (from ~0.3 to ~0.5 per ticket). This is the honest cost. AI-generated code passes review but has subtle edge-case misses.

The net is still strongly positive, but only because I treat AI output as a first draft requiring review, not as final code.

## The trade-off I keep coming back to

Speed vs. understanding. When I let AI write a module I didn't fully read, I paid for it later — sometimes weeks later, debugging something I "wrote" but didn't understand. My rule now: I will not merge code I cannot explain line by line in a standup. If the assistant wrote it and I can't explain it, I either study it until I can, or I rewrite it.

That rule costs me some of the speed I gained. It's worth it. The developers who skip this step ship faster for a month and then drown in their own codebase.

## If you're starting out

1. Pick one tool and use it for two weeks before adding another.
2. Track cycle time and bug rate before and after. Memory lies; numbers don't.
3. Never paste secrets, customer data, or proprietary algorithms into a hosted assistant. Use local or approved enterprise endpoints for sensitive code.
4. Keep a "rejection log" for one week — note every AI suggestion you rejected and why. You'll learn more about your own blind spots than from any tutorial.

AI doesn't make you a 10x developer. It removes friction from the parts of the job that were never the interesting part anyway. The interesting part — understanding the problem, choosing the design, owning the outcome — is still entirely yours.
