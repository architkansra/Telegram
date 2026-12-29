# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Slows Me Down)

A payment-webhook handler that once took me a week now takes two days. The framework did not change. The difference was that I stopped treating my AI assistant like a search engine and started treating it like a junior developer who needs a written spec.

Here is the workflow I run on real features, plus the part that still costs me time.

## 1. Write the spec before the prompt

I keep a `SPEC.md` in the repo root for any feature larger than a bugfix. Three sections, nothing fancy:

- **Inputs/outputs** — request shape, response shape, status codes.
- **Invariants** — "amount must be non-negative", "idempotent on retry".
- **Out of scope** — what I am explicitly not building.

Then my first prompt is boring on purpose:

> Implement `handleWebhook` per `SPEC.md`. Do not add retry logic or logging beyond what the spec lists. Show me the diff only.

The "do not" line matters more than anything else. Without it, the model happily invents a retry queue, a metrics emitter, and a dead-letter table I never asked for. Spec-first keeps the diff small and reviewable.

## 2. Feed context, not vibes

Pasting a single file and asking "why is this slow?" gets a generic lecture. I instead give three things:

1. The function.
2. Its callers (one or two levels up).
3. A concrete failure: input, expected output, actual output.

That is it. No "please analyze deeply" fluff. A prompt that includes a failing test case plus the call site gets a useful answer roughly four out of five times in my experience. A prompt with just the file gets a useful answer maybe one in three.

For multi-file edits I use an editor that can hold several files in context at once. The rule I follow: if I cannot fit the relevant files on one screen of context, the feature is too big to delegate in one shot. I split it.

## 3. Let it draft tests first

This is the single biggest unlock. I write the test names and edge cases by hand, then ask the model to fill in the bodies.

```
// tests/webhook.test.ts
describe("handleWebhook", () => {
  it("returns 200 on valid payload", async () => {});
  it("returns 400 when amount is negative", async () => {});
  it("is idempotent on duplicate event id", async () => {});
  it("returns 500 and logs when downstream DB is down", async () => {});
});
```

I hand it that skeleton and say: "Implement these tests using the existing test helpers. Do not modify production code." Then I run them — they fail, as expected. Then I ask it to make them pass, one test at a time, checking the diff each round.

Why this order? Because generated tests written *after* the code tend to assert what the code does, not what it should do. Writing the assertions myself keeps the model honest.

## 4. Use it for the boring seventy percent

Where I consistently get real speedups:

- **Glue code** — mapping one DTO to another, writing the Zod schema from a TypeScript type, generating migration boiler
