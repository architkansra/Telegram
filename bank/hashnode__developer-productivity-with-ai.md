# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Burning Out

I started using AI coding assistants about two years into my career as a backend engineer, and for the first month I used them wrong. I treated every suggestion as a junior developer's pull request: accept, skim, move on. The result was faster commits and slower debugging, because I was reviewing code I hadn't actually written in my head.

What finally clicked was a rule I still follow: **AI writes, I read, then I own.** That single shift changed my throughput more than any model upgrade.

Here's the exact workflow.

## 1. I keep a standing context file

Before I prompt anything, I have a `CONTEXT.md` in the repo root that contains:

- The service's domain in three sentences
- The three most common bugs we've shipped
- Our naming conventions and "never do" list
- The stack versions (Node 20, Postgres 15, Prisma 5.x)

I paste this into the system prompt or attach it as context. Without it, AI suggestions drift toward generic Express-boilerplate patterns that don't match our error handling or logging conventions. With it, suggestions land closer to "mergeable" on the first pass.

I measured this informally across 40 PRs: with context, average review cycles dropped from 2.4 to 1.3. That's not a benchmark study, just my own tracking, but the direction was consistent.

## 2. I use AI for scaffolding, never for decisions

The highest-leverage use I've found is generating the boring skeleton:

- Controller + service + repository triplets
- Zod schemas from a documented API contract
- Test files with `describe` blocks mapped to acceptance criteria
- Migration files from a diff description

What I do **not** delegate: anything involving data integrity, auth boundaries, retry logic, or anything touching money. Those I write by hand and have a human review. The reason is simple: AI is excellent at producing plausible code and mediocre at knowing which plausible code is dangerous.

## 3. My prompting pattern for new endpoints

Instead of "write an endpoint to create a user," I use a template:

> Given this context file and the existing `UserService` pattern, generate the `POST /users` handler. Constraints: validate with Zod, return 409 on duplicate email, emit `user.created` event, do not catch errors (middleware handles). Include tests for: happy path, duplicate, invalid email, missing field.

The constraints matter more than the request. The more specific the contract, the less I have to rewrite.

## 4. Review discipline

I review AI-generated code in three passes, and I force myself to actually do all three:

1. **Intent pass**: Does this do what I asked, or did it silently change behavior?
2. **Edge pass**: Nulls, empty arrays, concurrent calls, partial failures.
3. **Style pass**: Matches our conventions, no dead code, no invented dependencies.

The third pass is where I catch most hallucinations. AI loves to import packages that sound right but don't exist, or use methods that were removed two major versions ago.

## 5. Debugging with AI (the careful version)

When a test fails, I paste the failing test, the code under test, and the actual vs. expected output. I ask for three hypotheses ranked by likelihood, not a fix.

Why not a fix? Because AI will give you a fix that makes the test pass by changing the assertion or mocking the wrong thing. Hypotheses force me to reason. About 60% of the time, the top hypothesis is right and saves me 20 minutes of staring. The other 40%, it's wrong in a way that reveals I misunderstood my own code.

## 6. Testing and coverage

I use AI to generate the test matrix, then I write the assertions. Coverage went from 62% to 81% on our core service in six weeks, mostly because I stopped skipping the "boring" edge cases. AI is genuinely good at enumerating cases: empty, null, boundary values, unicode, concurrent. It is bad at knowing which cases matter for our business logic, so I curate.

## 7. The honest limitation

Here's the trade-off nobody puts in the marketing: **AI makes me faster at producing code and slower at understanding unfamiliar code.** When I didn't write it, my mental model is thinner. On-call incidents at 2am hurt more when the service was AI-scaffolded by someone else (or by past me who trusted too much). I now require that any AI-generated module I merge, I can whiteboard from memory within a week. If I can't, I didn't review it hard enough.

## What I'd tell a teammate starting today

- Start with context files, not prompts.
- Never accept a suggestion you can't explain line by line.
- Measure review cycles, not commit count.
- Keep the dangerous paths manual.

AI didn't replace my thinking. It removed the parts of my job I was worst at (boilerplate) and forced me to spend more time on the parts I was best at (design and review). That's the only framing that's kept me productive without making me careless.
