# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Drowning in Review

I used to treat AI coding assistants like a search engine with autocomplete. Type a comment, accept the suggestion, move on. That phase ended the day a hallucinated helper function made it into production and broke checkout for half a morning. Since then I have rebuilt my workflow around AI as a junior pair programmer instead of a magic oracle, and the output is measurable.

Here is the exact setup, the numbers, and the one trade-off I still have not solved.

## The three tools I keep open

I run three tools in parallel, each with a distinct job:

- **GitHub Copilot** inside VS Code for inline completion and small refactors.
- **Cursor** for multi-file edits where I need the model to see the whole directory.
- **Claude** in a browser tab for architecture questions, log analysis, and rubber-ducking.

I do not use one tool for everything. Copilot is fast but shallow. Cursor understands project structure but is slower. Claude reasons well but cannot edit my files. Splitting roles cut my context switching.

## Workflow one: boilerplate I no longer type

Express route handlers, Zod schemas, Prisma queries, React form wiring. I write the interface and the validation contract as a comment, then let Copilot fill the body.

Example prompt-as-comment:

```ts
// POST /users: validate email + password, hash password with bcrypt,
// insert via prisma.user.create, return 201 with user id only
```

Copilot produces the handler in seconds. I spend my time on the contract, not the plumbing. On the billing module this took a 40-minute task down to about 6 minutes, including review.

The catch: Copilot will happily invent a `hashPassword` helper that does not exist. I grep every generated import before accepting.

## Workflow two: tests I used to skip

I was inconsistent about unit tests for pure utility functions. Now I paste the function into Cursor and ask for tests covering edge cases. The model suggests cases I forget: empty arrays, unicode strings, nullish inputs.

On the billing module, test coverage moved from 62 percent to 84 percent in one pass. More importantly, two of those generated tests failed against my own code and exposed a rounding bug in invoice totals. The AI did not write perfect tests, but it wrote tests I would not have written, and that is the value.

## Workflow three: debugging with a second brain

When a stack trace lands, I paste it into Claude with the relevant function and ask for the most likely root cause, ranked. I do not accept the answer. I use it to narrow where I look.

This cuts triage time. A null reference that used to take 25 minutes of print-statement archaeology now takes about 8, because the model surfaces the three probable causes and I check them in order.

## The numbers after three months

- Average pull request diff: 400 lines down to 180 lines, because I split AI output into smaller, reviewable commits.
- Review comments from teammates: roughly flat, which tells me speed did not come at a quality cost.
- Time from ticket to merge: about 35 percent faster on CRUD-heavy work, barely faster on novel algorithmic work.

That last number is the honest one. AI shines on repetition and shrinks on novelty.

## The limitation I have not solved

The model is confidently wrong about domain logic. It does not know that a "cancelled" invoice still needs a credit note, or that our retry policy caps at three attempts. It generates plausible code that violates business rules I never stated.

My current mitigation is a rule I enforce on myself: no AI-generated code merges without a test that encodes the business rule. If I cannot write that test, the code does not ship. This slows me down, and that is the point. The speed gain is real, but it is not free, and treating it as free is how bugs reach users.

## If you want to start tomorrow

1. Pick one repetitive task you do weekly. Write the contract as a comment. Let the assistant fill the body. Review every line.
2.
