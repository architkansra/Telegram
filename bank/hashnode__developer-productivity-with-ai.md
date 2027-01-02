# Developer productivity with AI

# Developer Productivity with AI: A Practical Playbook for Shipping Better Code

I keep a small text file next to my editor called `friction.log`. Every time I stall on a task, I write down the reason: unclear requirement, flaky test, unfamiliar API, boilerplate, review waiting, environment drift. After a few weeks of notes, the pattern is hard to ignore: a lot of lost time is not hard thinking. It is translation work — turning intent into scaffolding, remembering syntax, hunting examples, writing the third nearly identical adapter.

That is where AI assistance earns its place. Not as a magical senior engineer sitting beside you, and not as a replacement for judgment, but as a very fast pair of hands for the parts of software work that are mechanical, repetitive, or well-trodden. The gains are real when the workflow is disciplined. The losses are also real when teams let generated code flow straight into the codebase without ownership.

This article is the setup I use to make AI useful without making the repository sloppy.

## The mental model: use AI for compression, not abdication

The most reliable way I think about AI in development is compression. It compresses the distance between “I know what I want” and “there is a plausible implementation in front of me.” It does not compress accountability. If the code merges, you own it.

In practice, I split work into three buckets:

1. **Mechanical**: DTOs, serializers, CRUD endpoints, migration sketches, test scaffolds, regex, shell one-liners, documentation drafts.
2. **Interpretive**: refactoring a module, explaining a stack trace, comparing two designs, finding edge cases.
3. **Judgment**: security posture, data modeling, product trade-offs, performance budgets, what not to build.

AI is strongest in bucket one, useful in bucket two, and dangerous if asked to run bucket three unchecked. The productivity win comes from spending less time on bucket one so bucket three gets more attention.

## A concrete workflow that holds up

Here is the loop I use for a typical feature.

### 1. Write the acceptance check before asking for code

Before opening an AI tool, I write three lines in the issue or commit message:

- What behavior changes.
- What must not change.
- How I will prove it works.

Example: “Add retry with exponential backoff to the webhook sender. Do not change payload schema. Prove with a unit test that simulates 429 then success, and a test that stops after 5 attempts.”

That tiny specification dramatically improves the first suggestion. Vague prompts produce vague code; precise constraints produce reviewable code.

### 2. Ask for a plan, not just an implementation

For anything larger than a trivial edit, I first ask:

> Given this module and these constraints, outline the change in 6 steps. List files you expect to touch and risks you see. Do not write code yet.

This surfaces bad assumptions early. If the plan says “modify the auth middleware” when I expected “wrap the HTTP client,” I correct it before a single line is generated. This step costs two minutes and saves an hour of untangling.

### 3. Generate small, compilable slices

I rarely accept a huge generated patch. I ask for one layer at a time: schema, then repository, then service, then transport, then tests. Each slice should compile or at least fail for an obvious reason. Small diffs keep review honest.

A useful prompt shape:

> Implement only the repository layer for `InvoiceStore`. Use the existing `db.QueryContext` pattern. Return typed errors. Do not touch handlers. Include table-driven tests for not-found and duplicate-key cases.

Specific file scope, specific pattern, specific tests, explicit “do not touch” boundaries. That is the difference between assistance and chaos.

### 4. Make the tests adversarial

Generated code often passes the happy path it imagined. I ask the model to attack its own output:

> List 10 failure modes for this implementation. Then write tests for the 3 most likely to cause production incidents.

This is one of the highest-value uses of AI. It is good at enumerating boring-but-real risks: null fields, timezone edges, retries after partial writes, idempotency keys, permission checks, off-by-one pagination, and error messages that leak internals.

### 5. Review like you did not write it — because you did not, exactly

My review checklist for AI-assisted code:

- Does it match the existing error-handling style?
- Are dependencies introduced for a real reason?
- Are names consistent with the domain language?
- Are edge cases handled or merely gestured at?
- Could a junior engineer explain this in a design review?
- Is there hidden network, filesystem, or clock access that breaks tests?

If any answer is shaky, I rewrite that section by hand. Editing is often faster than negotiating with a bad suggestion.

## Tooling that fits the loop

I use a mix rather than one oracle:

- **Editor completion** for boilerplate and obvious continuations.
- **Chat over the codebase** for “
