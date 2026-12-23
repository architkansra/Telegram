# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I spent years treating AI coding assistants like autocomplete on steroids — useful for generating boilerplate, dangerous anywhere else. That stance cost me roughly fifteen hours a week in unnecessary manual work. The shift came when I stopped asking AI to write code and started asking it to *argue* about code.

Here is the workflow that actually works for me, with the rough edges included.

## The core loop: draft, challenge, verify

I use Claude as my primary pair programmer, with Copilot as a secondary inline suggestion engine. The division of labor matters.

**Step 1: I write the skeleton by hand.** Function signatures, data shapes, module boundaries. No AI. This takes about ten minutes and prevents the most common failure mode: AI inventing architecture that looks plausible but violates constraints I never stated.

**Step 2: I hand the skeleton to Claude with a specific prompt structure.** I include the function signatures, a comment describing the invariant I want preserved, and one example input/output pair. The prompt looks like this:

```
Here are the function signatures for a rate limiter. 
Implement the body of `checkLimit` such that it returns false 
if more than `maxRequests` calls occur within `windowMs` milliseconds. 
Use a sliding window, not a fixed window. 
Do not add any dependencies.
```

Claude gets this right about seventy percent of the time on the first pass. The other thirty percent usually involve off-by-one errors in timestamp comparisons or a subtle mutation bug in the request log array.

**Step 3: The challenge round.** Before I accept any AI-generated function, I paste it back with: "Find three ways this implementation could break. Be specific." This single step catches roughly eighty percent of the bugs that would have reached code review. The AI hallucinates occasionally, but the majority of its critiques are legitimate edge cases — empty arrays, concurrent access, timezone assumptions in date parsing.

**Step 4: I write the tests.** Not the AI. This is non-negotiable for me. I write tests based on the invariant, then run them against the AI's implementation. If a test fails, I diagnose manually rather than asking the AI to fix it. Asking the AI to fix its own failing tests is where I see developers waste entire afternoons in circular debugging loops.

## Where the real time savings live

The biggest productivity gains are not in writing code. They are in three places:

**1. Reading unfamiliar codebases.** I paste a module I have never seen and ask: "Explain the data flow through this function. What would break if the input were empty?" This turns a two-hour archaeological dig into a twenty-minute guided tour. Accuracy is around sixty percent — good enough to orient, not good enough to trust blindly.

**2. Generating test data.** I feed Claude a schema and ask for fifty realistic rows with edge cases included. This takes thirty seconds instead of forty-five minutes of manual fixture creation. I spot-check five rows for realism, then use the batch.

**3. Writing migration scripts.** These are tedious, low-risk, and pattern-heavy. I provide the before and after schema, and Claude writes the transform. I review every line, but the mechanical translation work drops from hours to minutes.

## The numbers

Across a typical week: I save about twelve hours total. Four hours from test data generation, three from migration scripts, three from codebase orientation, and two from first-draft implementations that I would have written anyway but slower.

The cost: I spend about two additional hours reviewing AI output carefully. Net gain of ten hours per week, but only because I maintained strict boundaries on what AI is allowed to touch.

## The honest limitation

AI is excellent at the middle of the problem and terrible at the edges. It handles the eightieth percentile case beautifully — standard CRUD, common data transformations, typical API patterns. It systematically fails at the edge cases: concurrency, partial failures, retry logic with idempotency, anything involving timezones or floating-point precision.

My rule: AI writes the happy path. I write the error handling. This is not a philosophical stance. It is a pattern I have observed across hundreds of generated functions. When I let AI write error handling, I get plausible-looking catch blocks that swallow exceptions, log nothing, and return undefined. When I write it, I know what the caller needs to see.

The trade-off is velocity versus ownership. I ship faster, but I own every line. If a bug ships, I cannot blame the tool. That psychological contract — I am the author, AI is the typist — is what keeps the workflow sustainable long-term.
