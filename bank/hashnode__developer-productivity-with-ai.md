# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Grip on It)

I spent the first six months of using AI coding assistants either fighting them or blindly trusting them. Both modes failed. The fighting wasted time; the trusting introduced bugs I found at 2 a.m. What finally worked was treating AI like a very fast junior developer who never sleeps, never gets bored, and never once understands my business context unless I hand it over explicitly.

Here's the system I landed on.

## The 30-Minute Rule for First Drafts

When I start a feature, I give myself 30 minutes to write the scaffolding by hand — types, interfaces, the public function signatures, the test file with empty test cases. Only then do I bring in AI to fill bodies. This single habit cut my "I don't know what I wrote" moments to near zero.

The reason: if I let AI generate the whole thing, I can't tell which parts are load-bearing. If I define the contract first, AI is just implementing an interface I already understand. I can review the diff against my own mental model instead of reverse-engineering someone else's.

## Context Is the Actual Lever

Most people think prompt quality determines output quality. In my experience, context quality does. A mediocre prompt with full context beats a clever prompt with none.

My context pack for any non-trivial task includes:

- The file I'm editing, plus its immediate imports
- The test file, even if empty
- One example of an existing similar function in the codebase (I paste it verbatim)
- A two-sentence description of the business rule: "Users can only edit drafts they own. Published items are read-only."
- The constraint list: "No new dependencies. Must stay under 50ms. TypeScript strict."

I keep this in a markdown file called `CONTEXT.md` at the repo root and paste it into every session. Updating it takes 90 seconds. The payoff is that the AI stops hallucinating APIs that don't exist in my codebase.

## Where AI Earns Its Keep

**Boilerplate and glue.** Data transformations, DTO mapping, CRUD endpoints, validation schemas. I give it the type and ask for the mapper. I review for null-safety and edge cases, then ship. This is maybe 40% of my typing time saved.

**Test generation, with a twist.** I don't ask "write tests for this function." I ask "write tests that would catch a bug where the discount is applied twice." Specific failure modes produce specific tests. Generic requests produce generic tests that pass against broken code.

**Refactoring with a safety net.** I rename, extract, or inline with AI, but only inside a file that has passing tests I wrote. The AI suggests; my test suite decides. If I can't verify the refactor with a test, I do it by hand.

**Explaining legacy code.** Pasting a 200-line function and asking "what invariants does this maintain?" has saved me hours of archaeology. The answers aren't always right, but they give me hypotheses to verify.

## Where I Stopped Using It

**Architecture decisions.** AI will confidently propose a microservice boundary that looks clean on a whiteboard and painful in production. I still whiteboard these with humans.

**Security-sensitive paths.** Auth flows, permission checks, anything touching PII. I write these by hand and have a second human review. AI here is a liability wearing a helpful face.

**Performance-critical hot paths.** It writes code that works and is slow. "Works" is not the bar when you're inside a tight loop over a million rows.

## The Review Habit That Matters

I stopped reviewing AI output the way I review a colleague's PR. Colleagues have judgment; AI has pattern-matching. So my review checklist changed:

1. Does it handle the empty case?
2. Does it handle the null case?
3. Are there magic numbers or strings I didn't ask for?
4. Did it silently change a function signature I didn't ask it to touch?
5. Does it actually compile, or did it invent an import?

That last one catches more than you'd expect. AI will confidently import `validateEmail` from a package that exports `isEmail`. The diff looks plausible. The build fails.

## The Honest Trade-off

The limitation I hit hardest: **AI makes me faster at writing code and slower at understanding it.** There's a real risk that six months from now I can ship features I can't fully explain, because I never built the mental model — the AI did.

My countermeasure is boring: one day a week, no AI. I write a small feature or fix entirely by hand, including the tests. It keeps the muscle memory alive and reminds me what friction actually feels like, which in turn makes me a better judge of when AI's output is genuinely good versus merely plausible.

## A Starting Point If You Haven't Adopted This Yet

Pick one boring, well-tested module in your codebase. Use AI to refactor it. Run the tests. If they pass and you can explain every line of the diff, you've found the right scope. Expand from there. If the tests fail or you can't explain something, shrink the scope until you can.

Speed without understanding is just technical debt with a faster delivery date. The goal isn't to write less code — it's to write the right code, and to still be the person who knows why it's right.
