# Developer productivity with AI

# I Stopped Writing Boilerplate by Hand: How AI Actually Changed My Coding Hours

I used to spend the first 40 minutes of every feature writing the same scaffolding I'd written a hundred times before: route handlers, DTO validation, test stubs, the boring glue between "idea" and "running code." AI didn't make me a 10x developer. It just gave me those 40 minutes back, consistently, across roughly 200 tasks last year. That's the honest summary. Everything below is what I had to figure out to get there without letting quality slip.

## The shift that actually mattered

The biggest change wasn't autocomplete. It was changing *when* I reach for AI.

Early on, I used it like a fancy Google: "how do I parse a cron expression in Node." That saved minutes. The real gains came when I started using it at the boundaries of tasks — the parts where I know exactly what I want but the typing is mechanical. Specifically:

- Generating the *shape* of code from a contract, not the logic.
- Writing the first pass of tests from a spec.
- Producing migration scripts from a diff I already understand.

When AI writes the parts I'd skim anyway, I keep my attention for the parts that need it.

## My actual workflow

I keep it boring and repeatable. Nothing here requires a paid tier beyond a standard Copilot/Cursor subscription.

**1. Write the contract first, by hand.** TypeScript interface, Zod schema, or OpenAPI fragment. This takes 3-5 minutes and is the single highest-leverage habit. AI is dramatically better when given a precise target than when given "build a user endpoint."

**2. Prompt with the contract + constraints.** Example prompt I reuse:

> Given this interface and these invariants, write a route handler using our error-handling middleware pattern. Return 400 on validation failure with the field-level error shape. No comments. Match existing style in `src/routes/orders.ts`.

That last sentence — "match existing style in [file]" — is doing more work than the rest of the prompt. It anchors the output to my codebase instead of generic tutorials.

**3. Diff review, not trust.** I read every generated line the way I'd review a junior's PR. I've caught hallucinated imports (a package that doesn't exist), wrong HTTP status codes, and a subtle bug where it swapped `updatedAt` and `createdAt` in a timestamp comparison. None of these would have been caught by "looks right."

**4. Run, don't skim.** Generated code compiles more often than it's correct. I run the handler against a real request and watch the logs. The 30 seconds this takes has saved me from shipping at least a dozen subtle regressions.

**5. Tests last, but mandatory.** I ask for tests only *after* the implementation is merged into my head. Test generation before understanding produces tests that assert the wrong behavior — they pass, and they're wrong.

## Where the time actually went (rough numbers)

Over a quarter of mixed backend/infra work:

- Boilerplate scaffolding: ~45 min/day → ~8 min/day
- Writing tests for happy paths: ~30 min/day → ~12 min/day
- Documentation and commit messages: ~20 min/day → ~6 min/day
- Debugging generated code: +5-10 min/day (new cost)
- Reviewing diffs carefully: +15 min/day (new cost, non-negotiable)

Net: about 60-75 minutes reclaimed per day. Not 10x. Real, sustained, and boring — which is what makes it stick.

## The one honest limitation

AI makes me faster at producing code I *already know how to write*. It does not make me faster at code I don't understand. I tried using it to implement a CRDT merge for a collaborative feature and burned two days cleaning up something that compiled but was subtly wrong on concurrent edits. The tool has no model of correctness beyond "looks plausible," and plausibility is a trap in distributed systems.

My rule now: if I can't write a test that would catch a wrong answer, I can't let AI write the implementation. That rule alone has prevented most of my worst outcomes.

## A small habit that compounded

I keep a `prompts.md` in each repo with the 4-5 prompts that work well for that codebase, with real file paths filled in. When I onboard someone, they get productive with AI on day one instead of spending a week discovering that "use our patterns" is too vague. It's the cheapest documentation I've ever written.

## Closing

The developers I see getting real value aren't the ones with the fanciest prompts. They're the ones who treat AI output like a pull request from someone who types fast and understands nothing. Trust the speed. Verify the substance. Ship the rest.
