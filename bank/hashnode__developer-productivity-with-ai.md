# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Trusting It Blindly)

The first time I let an AI assistant write a full feature end-to-end, I spent two hours debugging code that looked correct but silently dropped edge cases. Since then I stopped treating it as a junior developer and started treating it as a fast, slightly unreliable intern. That shift is what made the productivity gains real.

Here is the exact setup that works for me, with the trade-offs included.

## The three tasks where it saves real time

I measure everything in calendar time, not lines of code. On a typical week, AI assistance saves me roughly four to six hours, and it comes from three places.

**1. Scaffolding and boilerplate.** New API route, database migration, or component skeleton. I describe the shape once — routes, validation rules, response codes — and get back a draft I would have typed in twenty minutes. The catch: I still read every line before committing. The time saved is in typing, not thinking.

**2. Test generation against existing code.** I paste a function with its inputs and outputs and ask for unit tests covering happy path, boundary values, and one adversarial case. This is where I get the biggest leverage, because writing tests is the task I procrastinate on. The generated tests are never perfect, but they give me a skeleton I can correct in five minutes instead of inventing from scratch in thirty.

**3. Explaining unfamiliar code.** When I inherit a module with no documentation, I paste it and ask for a walkthrough of data flow and side effects. The accuracy is good enough to orient me, and bad enough that I verify anything load-bearing against the actual source.

## Where it consistently hurts

Two failure modes show up often enough that I plan around them.

**Stale or invented APIs.** The assistant confidently references methods that do not exist in the version I have pinned, or returns library calls that were removed releases ago. My rule: any generated code touching an external dependency gets compiled and run before I trust it, never reviewed by eye alone.

**Overconfident refactors.** Ask it to "clean up" a function and it will happily rewrite working logic in a way that changes semantics. I only accept refactors where I have a test suite green before and after, and where the diff is small enough that I can reason about each change.

## My actual workflow

I keep it to a four-step loop:

1. **Scope narrowly.** One function, one file, one test. Large prompts produce large nonsense.
2. **Paste context.** Relevant types, interfaces, and the current implementation. Context beats clever prompting every time.
3. **Ask for options, not answers.** "Give me two approaches with trade-offs" beats "write this." I pick and adapt.
4. **Run, don't read.** Execute the result, watch failures, paste errors back. The assistant is much better at fixing concrete errors than at preventing them.

A concrete example: I needed to add retry logic with exponential backoff to an HTTP client. I pasted the client interface and asked for two implementations — one recursive, one loop-based — each with a max-attempt parameter and a jittered delay. The loop version was cleaner. I then asked it to add tests for the boundary where the final attempt fails, ran them, found the off-by-one in the attempt counter, and fixed it manually. Total time: twelve minutes. Manual estimate: forty.

## The honest limitation

The trade-off is cognitive load in a different shape. I spend less time typing and more time reviewing, and reviewing AI-generated code requires a different kind of attention — I am checking for plausibility, not recalling intent. On days when I am tired, that review degrades faster than my own coding would. So I have a simple rule: no AI-assisted changes to code paths involving money, authentication, or data deletion unless a second human reviews the diff.

## What I would tell a teammate starting out

Treat it as a typing accelerator with a 70% correctness rate, not an oracle. Keep prompts small, always run the output, and never merge generated code you could not have written yourself. The productivity gain is real, but it lives in the gap between "draft exists" and "draft is trusted" — and closing that gap is still your job.
