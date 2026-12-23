# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I've been writing software professionally for nine years. Over the past couple of years, I've integrated AI assistants into nearly every stage of my development workflow. Some of it genuinely changed how I work. Some of it is overhyped garbage. This is what actually stuck.

## The setup that works for me

I use three tools consistently: GitHub Copilot in my editor, Claude for longer reasoning tasks, and a simple shell script that pipes git diffs into a prompt template for commit messages and PR descriptions.

The Copilot autocomplete is the single biggest time-saver. I type a function signature, and it completes the body about 70% of the time in a way I'd accept as-is. For the other 30%, it gives me a starting structure I can edit faster than writing from scratch. My rough estimate: I save around 45 minutes per day on boilerplate and repetitive code. That's not nothing, but it's also not the "10x developer" fantasy.

The bigger win is context switching. I used to spend 15 minutes reading documentation for an API I'd used before but forgotten the specifics. Now I paste the docs snippet in and ask for a working example. That's maybe 3 minutes instead. Multiply that across a day and the savings compound.

## Where AI actually shines

**Test generation.** I write the implementation, then ask the assistant to generate edge cases. It's surprisingly good at spotting null checks, empty arrays, and boundary conditions I miss when I'm tired. I still review every test, but the starting point is higher quality than my first draft.

**Refactoring.** Renaming variables, extracting functions, converting callbacks to async/await. These are tedious, mechanical transformations that I used to dread. Now I highlight the block, describe the refactor, and spend 30 seconds reviewing instead of 5 minutes doing it by hand.

**Explaining legacy code.** When I inherit a module with no tests and no documentation, I paste chunks into Claude and ask it to explain the control flow. It gets the broad strokes right most of the time. It's wrong often enough that I verify against the code, but even being 80% right saves me hours of tracing.

## Where it falls apart

**Architecture decisions.** I've tried asking AI to design systems. The output looks reasonable on the surface. Dig in and you'll find it suggests patterns that are technically correct but operationally absurd for your scale. It recommended a microservice architecture for a project with four endpoints and one developer. It suggested Redis caching for data that gets read twice a day. These aren't bugs; they're pattern-matching without context.

**Debugging complex issues.** When the bug involves timing, race conditions, or interactions between three services, AI suggestions are usually noise. It pattern-matches on the error message and gives you the most common cause, which is rarely the actual cause in a complex system. I've wasted hours going down AI-suggested rabbit holes that turned out to be red herrings.

**Anything requiring taste.** Naming things, structuring a codebase for future extensibility, deciding what to abstract and what to leave inline. These require understanding the product roadmap and team dynamics. AI doesn't have that.

## My daily workflow

1. Morning: Review yesterday's Copilot completions that I accepted. Occasionally I catch one I shouldn't have. This takes 5 minutes and has prevented at least three bugs from reaching production.
2. Coding: Copilot autocomplete on, Claude open in a side tab for questions.
3. Before committing: Run my diff-to-PR-description script. Edit the output. It gets me 80% there.
4. Code review: I don't use AI for reviewing others' code. I tried it. It misses the things that actually matter (logic errors, missing edge cases) and flags style nitpicks. Human review is still better here.

## The honest trade-off

The real cost nobody talks about: I'm slower at writing code without AI now. My muscle memory for boilerplate has atrophied. When I'm on a machine without Copilot, I feel it. That's a dependency I didn't intend to create, and it bothers me more than I expected.

The fix I've settled on: one day a week, I disable autocomplete entirely. I write everything by hand. It's painful for the first two hours, then my brain adjusts. I think this keeps the underlying skill sharp while still getting the productivity benefit the other six days.

## The bottom line

AI makes me maybe 20-30% faster on average. Not 2x. Not 10x. The gains are real but concentrated in specific areas: boilerplate, test scaffolding, documentation lookup, mechanical refactoring. For anything requiring judgment, it's a distraction.

If you're spending hours configuring prompt templates and evaluating model benchmarks, you're probably doing it wrong. Pick one tool, learn its quirks, and get back to shipping.
