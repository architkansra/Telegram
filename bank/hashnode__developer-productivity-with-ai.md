# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Understanding)

I use AI assistants every day, and the honest truth is that they made me faster only after I stopped treating them like a faster typist. The speedup didn't come from generating more code. It came from removing the parts of my job that were never really engineering in the first place: hunting for syntax I half-remembered, scaffolding tests, and translating between languages and formats.

Here's what my workflow actually looks like after a lot of trial and error.

## The four places it genuinely saves me time

**1. Test scaffolding.** I write the first test by hand so the intent is mine. Then I ask the assistant to generate the remaining cases, including edge cases I list explicitly. A suite that used to take me forty minutes now takes about eight. The catch is I still read every generated assertion, because the model happily invents plausible-looking expectations that don't match my actual contract.

**2. Translating between formats.** JSON to TypeScript types, a SQL query to an ORM call, a shell one-liner to a Python script. These are mechanical transformations with a clear correct answer, and that's exactly where models shine. I still run the output.

**3. Explaining unfamiliar code.** When I drop into a legacy module, I paste a function and ask "what are the invariants here, and what would break if I changed X?" I treat the answer as a hypothesis, not documentation. It's wrong about a third of the time on subtle state, but it's right often enough to point me at the right files.

**4. Regex and date parsing.** I stopped memorizing. I describe the pattern in plain English, get a candidate, run it against ten hand-picked cases, and iterate. Net result: fewer regex bugs, because I actually test them now instead of guessing.

## Where it makes me slower

This is the part nobody puts in the marketing. AI slows me down in three specific situations:

- **Large refactors across many files.** The model loses coherence past a certain context size. I've watched it confidently rename something in six files and silently break the seventh. For anything touching more than three or four files, I plan the change myself and use the assistant only for the mechanical edits within each file.
- **Anything involving money, auth, or data deletion.** I write these by hand. The model's defaults are "helpful," not "safe," and the failure modes are expensive.
- **Debugging subtle state bugs.** When the bug is in my mental model, the model just mirrors my confusion back at me with more confidence. Rubber-ducking with a human still wins here.

## My non-negotiable rules

I wrote these down after losing an afternoon to a plausible-looking bug and they've stuck:

1. **I read every diff line before committing.** If I can't explain a line, I delete it. "The AI wrote it" is not a review.
2. **I never paste secrets or customer data.** Obvious, but worth saying, because the temptation to paste a real log to get a faster answer is real. I scrub or synthesize.
3. **I keep a prompt notebook.** When a prompt works well, I save it. Reusing a refined prompt for "write a property-based test for this pure function" beats re-explaining the context from scratch every time.
4. **I separate generation from decision-making.** The assistant proposes; I decide. The moment I let it choose the approach, I stop understanding my own code.

## The tooling, honestly

I use inline completion for the mechanical edits and a chat interface for exploration and explanation. I don't care much which vendor; I care that the tool shows me a clear diff and lets me accept line by line. The features that matter to me are local context awareness and the ability to pin files to the conversation. Everything else is marketing.

## The limitation I keep coming back to

AI optimizes for code that *looks* correct. It has no stake in correctness, no runtime, no memory of the bug it introduced last week. That responsibility doesn't go away; if anything, it gets harder, because reviewing generated code is more cognitively expensive than reviewing code I wrote. I'm more productive overall, but my job shifted from typing to judging, and judging is the harder skill.

If you're adopting these tools, budget time for that learning curve. The payoff is real, but it arrives after you stop trusting the first answer.
