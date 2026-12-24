# Developer productivity with AI

# How I Cut Feature Delivery Time in Half With AI — Without Losing Control of the Codebase

I build and ship features for a living, mostly in TypeScript and Python. For a long time I treated AI coding tools as a fancy autocomplete that was faster at typing what I was already going to type. That was a mistake. The real gain came when I stopped using them to write code faster and started using them to decide *what* to write — then let them handle the mechanical parts under strict review.

This is the workflow I settled on after months of trial and error, including the parts that wasted time and the one trade-off I still haven't fully solved.

## The honest baseline

Before any AI tooling, a typical medium feature — say, a new API endpoint with validation, persistence, tests, and docs — took me about 4 to 5 working days. Roughly 40% of that was thinking and design, 40% was typing and wiring, 20% was debugging and review.

AI barely touched the thinking 40%. It attacked the typing 40% and, when I used it right, the debugging 20% too. My current number for the same class of feature is 2 to 2.5 days. That's the honest claim. I'm not 10x faster; I'm about 2x faster on the parts that were never the bottleneck in the first place.

## The stack I actually use

I keep it boring on purpose:

- **Cursor** as the editor, with Claude Sonnet as the primary model and GPT-4o as a second opinion.
- **GitHub Copilot** inline, only for completions inside a single function. I turn it off for multi-file edits.
- **Claude** in a browser tab for design conversations before I touch code.
- Total cost: about $40 per month. I've tried spending more and it didn't move the needle.

The expensive part is not the subscription. It's the discipline of not letting the model touch files I haven't read.

## The workflow, step by step

### Step 1: Write the spec by hand, then argue with the model

I write a short spec in Markdown — endpoints, data shapes, edge cases, non-goals. Usually 150 to 300 words. Then I paste it into Claude and ask: "What's ambiguous here? What will break in production?" I iterate until the spec has no open questions I care about.

This takes 30 minutes and saves me a day. The model is genuinely good at finding the edge case I forgot because I was thinking about the happy path.

### Step 2: Generate a plan, not code

I ask for a file-by-file plan with the public interface of each function sketched in, but no implementation. I review that plan as if a junior developer wrote it. If I can't explain why a file exists, I cut it.

### Step 3: Implement one slice at a time

This is where most people go wrong. I implement vertical slices — one endpoint, its validation, its persistence, its test — and I review the diff before moving on. I never ask the model to "build the feature." I ask it to "implement the create endpoint in `routes/orders.ts` following this interface," and I paste the interface.

I keep each prompt under about 200 lines of context. Past that, quality drops noticeably and the model starts inventing helpers that already exist.

### Step 4: Tests first, then ask the model to break them

I write the test file myself — the cases I care about, including the ugly ones. Then I ask the model to add cases I missed and to suggest mutations that would make each test fail. I've caught three real bugs this way that I would have shipped.

### Step 5: A separate review pass

I do a final read of the diff in plain diff view, no AI, on a different day if I can. About one in five AI-written blocks gets rewritten by hand. The rest ships.

## Where it actually saves me time

- **Boilerplate and plumbing**: DTOs, mappers, repository methods, migration files. Easily 60% faster.
- **Refactors across many files**: renames, signature changes, updating call sites. This used to be an afternoon; now it's 20 minutes with a careful prompt and a review.
- **Debugging stack traces**: pasting an error plus the relevant code and asking "what are the three most likely causes" is faster than grep-and-guess for me.
- **Documentation**: README sections, OpenAPI descriptions, changelog entries.

## Where it wastes my time

- **Anything requiring taste about the codebase**: naming conventions, where a function belongs, whether to abstract. The model suggests the generic version; I want the one that fits this repo.
- **Performance work**: it confidently optimizes the wrong thing. I don't use it here.
- **Security-sensitive code**: auth, token handling, anything crypto. I write it by hand and review twice.

## The limitation I haven't solved

The trade-off I still wrestle with: speed of generation versus depth of understanding. When I accept a block I wrote in 30 seconds instead of 10 minutes, I also skip the 10 minutes of reading that block would have forced. Six months later, when that block breaks, I'm slower to fix it because I never really learned it.

My mitigation is procedural and imperfect: I require myself to be able to explain every function in my own words before I commit it, and I write a one-line comment on anything non-obvious. It costs time. It's still cheaper than the alternative.

## Numbers, for honesty

- Medium feature: 4–5 days → 2–2.5 days.
- Bug fix with
