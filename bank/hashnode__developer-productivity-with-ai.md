# Developer productivity with AI

# The AI Workflow That Actually Stuck After I Stopped Chasing Hype

I spent about nine months treating AI coding tools like a magic button. I'd ask for a feature, paste whatever came back, then spend longer debugging it than I would have spent writing it myself. The turning point wasn't a better model. It was me admitting I was using these tools at the wrong altitude.

Here's the workflow I settled into. It's boring, specific, and it's the only one that survived a real sprint.

## Where AI genuinely saves me time

Three places, consistently.

**1. Drafting the boring skeleton.** When I need a new endpoint with validation, error handling, and a response shape, I describe the contract in a comment and let the model fill it in. I'm not delegating the design. I'm delegating the typing. On a typical CRUD endpoint this saves me roughly 20 to 30 minutes of mechanical work, and the output is usually 80% correct. The remaining 20% is where I earn my keep.

**2. Explaining unfamiliar code.** I point the model at a module I didn't write, give it a question like "what invariants does this function assume about its input?", and read its answer critically. It's wrong sometimes, but it's a faster starting point than grep and a prayer. I treat it like a junior dev's first read: useful signal, needs verification.

**3. Generating test cases from a spec.** Give it the function signature and the edge cases I care about, ask for test cases in my framework's syntax. I still write the assertions and the fixtures. The model's job is to make sure I didn't forget the empty array case.

## Where I stopped using it

**Architecture decisions.** Every time I asked "should I use X or Y?", I got a balanced answer that could have been copy-pasted from a blog post. It never knew my team's constraints, our deploy pipeline, or the fact that we already have three other things using Z. I now treat these prompts as a way to surface options I might have missed, not as a decision engine.

**Debugging anything subtle.** If the bug is a logic error that survived review, the model usually hallucinates a plausible cause and a fix that doesn't apply. I've wasted hours chasing confident nonsense. For subtle bugs I go back to the fundamentals: reproduce, minimize, bisect.

## The concrete setup

I use two tools, not ten. One is the inline autocomplete in my editor. The other is a chat panel I can feed a file or a selection into. I stopped switching between five different products. The friction of context-switching between tools erased the time I saved generating code.

Two rules I actually enforce:

- **Never accept a block longer than I could have written in five minutes without reading it line by line.** If I wouldn't review it carefully, I don't paste it.
- **Every generated function gets a test before it ships.** This single rule caught more bugs than any prompt engineering trick I tried.

## The honest trade-off

The limitation is real and I want to be upfront about it. AI assistance makes me faster at the parts of my job that were already mechanical, and it does nothing for the parts that require judgment. The risk is that the mechanical parts are also where junior developers build intuition. If I'm not careful, I ship code I don't fully understand, and I pay for it later in maintenance.

My mitigation is dull: I still read diffs. I still write the tricky parts by hand. I treat the tool as a very fast typist who doesn't know my codebase, because that's what it is.

If you adopt one thing from this, make it the test rule. It's the only guardrail that has actually held up under pressure.
