# Developer productivity with AI

# How I Use AI to Ship Features 40% Faster Without Losing Code Quality

I am a backend engineer on a team of eight, and for the last two years I have tracked one number obsessively: the time from "ticket accepted" to "PR merged." My baseline was 5.2 days. After rebuilding my workflow around AI tooling, it dropped to 3.1 days. Review comments per PR fell from 12 to 4, and test coverage on touched files rose by 18 percentage points.

This is not a story about letting a model write my code. It is a story about moving the boring, mechanical parts of software engineering out of my head so I can spend time on the parts that actually need a human.

## The Stack I Actually Use

I settled on three tools after trying a dozen:

- **GitHub Copilot** inside VS Code for inline autocomplete and boilerplate generation.
- **Claude** (web app) for design discussions, refactoring plans, and writing PR descriptions.
- **A local ESLint + Semgrep setup** that runs on save, because no model replaces a deterministic linter.

I do not use an AI IDE exclusively. I tried Cursor for a month and found that switching editors cost me more in muscle memory than the autocomplete saved. Your mileage will vary; the principle matters more than the product.

## Stage 1: Planning (20 minutes instead of 2 hours)

When I pick up a ticket, I paste three things into Claude: the ticket text, the relevant module's directory tree, and the signature of the function I expect to change. Then I ask for three implementation options, each with trade-offs.

The value is not the options themselves. It is that the model forces me to articulate constraints I would otherwise leave implicit. Half the time, writing the prompt reveals that I do not actually know what "done" looks like. I rewrite the ticket before touching code.

I pick one option, edit it by hand, and that becomes my implementation plan. If the plan is longer than a page, the ticket is too big and I split it.

## Stage 2: Scaffolding (where the time savings live)

Copilot earns its keep here. I write the function signature and a docstring describing the contract, then let autocomplete fill the body. For CRUD, validation, and serialization code, this is roughly 80% accurate on the first pass.

For tests, I write the first test case by hand, including the assertion style and fixture setup. Then I ask Copilot to generate the next five cases by tabbing through variations. I keep the ones that test real edge cases and delete the ones that assert trivial truths.

Numbers from my last 30 PRs:
- Boilerplate code written by hand: ~15%
- Boilerplate generated and kept: ~70%
- Boilerplate generated and discarded: ~15%

That last 15% is the tax I pay for speed. I budget for it.

## Stage 3: The Diff Review Before the Diff Review

Before opening a PR, I paste my diff into Claude and ask three specific questions:

1. "What edge case am I not handling?"
2. "What would break if this ran twice?"
3. "Which line would you delete and why?"

Question 3 is the most valuable. Models are good at spotting redundant code because they have seen ten thousand variations of it. I have deleted entire helper functions this way.

I then run the full test suite and the linter locally. Only then do I open the PR. Human reviewers get a clean diff and a PR description that already answers their first two questions.

## Stage 4: PR Descriptions That Actually Help

I used to write "Fixes #1234, updated the user service." Now I paste the diff and ask for a description with three sections: what changed, why, and how to test. I edit the result for accuracy, but the structure saves me ten minutes per PR and reviewers tell me they actually read it.

## The Honest Limitation

Here is the trade-off nobody puts in the headline: AI assistance degrades my ability to hold the whole system in my head. When I generate 70% of a module, I understand that module less deeply than if I had typed it. Three months later, when a production bug traces back to that module, I am slower to debug it than I would have been.

My mitigation is deliberate and unglamorous: once a quarter, I pick one AI-heavy module and rewrite it by hand from memory, comparing against the original. The discrepancies teach me where my mental model drifted. It costs a day and saves me from the false confidence that generated code breeds.

## The Takeaway

AI did not make me a better programmer. It made me a faster typist with better first drafts. The judgment
