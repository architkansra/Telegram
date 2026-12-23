# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Slows Me Down)

I'm a solo developer who ships a small SaaS on the side, and AI tooling genuinely changed my throughput — but not in the "10x developer" way the marketing implies. The gains are real, uneven, and easy to lose if you don't build habits around them. Here's what's worked for me, with the parts I got wrong first.

## Where AI earns its keep

I get the most value from AI on work that is *mechanical but not trivial*. Three categories:

1. **Boilerplate with a twist.** Writing a CLI flag parser is easy; writing one that handles nested subcommands, validation, and help text is tedious. I describe the desired behavior in a comment block and let the assistant draft it, then I rewrite the parts that smell off. A task that used to take 45 minutes now takes about 15, and most of that 15 is reading.
2. **Tests for pure functions.** Given an existing function and its type signature, I ask for edge cases. I don't trust the output blindly — I run them, and roughly one in four assertions turns out to be wrong about expected behavior. But even the wrong ones are useful, because they force me to articulate what the function *should* do.
3. **Explaining code I didn't write.** Pointing an assistant at a 300-line module and asking "what invariants does this rely on?" is faster than tracing it myself. I treat the answer as a hypothesis and verify it against the code.

What I don't use it for: anything touching money, auth, or data deletion. Those get written by hand, slowly, with tests first.

## A workflow that survived contact with reality

My loop for a feature looks like this:

1. Write the failing test. This is the spec; it's the one thing AI can't do for me, because it doesn't know my intent.
2. Let the assistant propose an implementation in a separate file or branch, not inline in my editor. Keeping it out of my main buffer forces me to review it as a diff rather than accept it as autocomplete.
3. Run the test suite. If it passes, I still read every changed line. About a third of the time I find something I wouldn't have written: a swallowed exception, an off-by-one in a boundary check, a `console.log` left behind.
4. Commit with a message that says what I changed and why, never "AI-generated."

The single biggest improvement was step 2. Inline autocomplete made me lazy and I merged code I didn't fully understand. Moving suggestions to a reviewable surface cost me speed and gained me confidence.

## Prompting habits that actually matter

Vague prompts get vague code. The prompts that work for me share three things:

- **Context, not just the task.** I paste the relevant types and the surrounding function, plus a one-line description of the codebase's conventions ("we use Result types, never throw").
- **Constraints.** "No external dependencies," "must handle null input," "keep it under 40 lines."
- **An example.** One input/output pair does more than a paragraph of description.

I keep a small snippet file of prompts I've reused. The best one I have is roughly: *"Implement X. Here is the type signature, one example, and the existing style. List any assumptions you made at the end."* That last sentence is the part that pays off — it surfaces the silent guesses I'd otherwise miss.

## Where it slows me down

Honest trade-off: AI is a confident generator of plausible-looking wrong code, and debugging that code takes longer than writing it from scratch. The failure mode I hit most often is **hallucinated APIs**. An assistant will happily call a method that doesn't exist on a library, with correct-looking arguments, and the error only shows up at runtime. My guardrails:

- Pin library versions in the prompt and check every call against the installed docs, not memory.
- Run the code before trusting it. Every time. No exceptions.
- Keep changes small. A 200-line AI diff is a liability; a 30-line one is a tool.

The other cost is **review fatigue**. Generating code is cheap, reviewing it isn't, and I've had weeks where I produced more lines than I could responsibly check. My fix was a personal rule: no AI-suggested diff over ~50 lines without a written note on why it's structured that way. It slows me down and that's the point.

## Security and privacy notes

I never paste production data, secrets, or customer identifiers into a prompt. For anything sensitive I either strip it to a synthetic example or run a local model. I also assume anything I send to a hosted assistant may be retained or reviewed, and I write prompts accordingly — no "here's our billing logic" with real account numbers attached.

## What I'd tell a teammate starting out

Don't optimize for lines written. Optimize for **verified understanding**. AI is best treated as a fast, unreliable junior developer: give it bounded tasks, review its work like you'd review a PR, and take the blame when it
