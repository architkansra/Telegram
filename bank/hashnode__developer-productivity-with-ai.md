# Developer productivity with AI

# How I Use AI to Ship Developer Work Faster Without Losing Control

I build small web apps, internal automations, and client utilities. My bottleneck was never typing speed. It was context switching: reading docs, translating a vague idea into a concrete interface, writing boilerplate, and then catching the small mistakes that slip through when I am tired.

AI helped most when I stopped treating it like an oracle and started treating it like a fast junior pair programmer with no memory of my codebase. Here is the workflow I actually use.

## Start with a task small enough to review in one sitting

I break work into chunks that take roughly 30 to 60 minutes to implement and 10 minutes to review. If a change touches more than 250 lines, I split it. That number is not magic; it is the largest diff I can review carefully on a laptop screen without scrolling fatigue.

For each chunk, I write three lines before opening an AI tool:

- What should this do?
- What are the inputs and outputs?
- What would make it obviously wrong?

That last line matters. If I cannot state a failure mode, I do not understand the task well enough to delegate it.

## Ask for the interface before the implementation

My first prompt is almost always about shape, not code:

> I need a function that takes a list of invoice objects with amount, currency, and dueDate, and returns a grouped summary by currency. Suggest a TypeScript interface and edge cases. Do not implement yet.

I want the AI to surface assumptions: null amounts, unknown currencies, empty arrays, timezone handling. Once the interface is agreed, implementation becomes much less surprising.

Then I follow with:

> Implement that interface. Keep it dependency-free. Add comments only where the logic is non-obvious.

## Use different tools for different jobs

I do not use one tool for everything.

- Inline completion is for boilerplate: imports, test setup, repetitive mapping, and obvious refactors.
- A chat model is for design discussion, error explanation, and generating a first draft of a module.
- My own terminal and test runner are the authority. I run the code before I trust it.

A useful split: if the task is "write this exact thing," inline completion is faster. If the task is "figure out why this behaves strangely," chat is better because I can paste the failing test and the surrounding code.

## Keep the prompt anchored to real code

Vague prompts produce vague code. I paste the relevant function, the failing test, or the schema. I also state constraints explicitly:

- "Do not change the public API."
- "Use the existing logger, not console.log."
- "Assume Node 20 is available."
- "Return null instead of throwing for missing records."

Those constraints remove a surprising amount of cleanup.

## Treat generated code as a draft, not a dependency

My review checklist is short:

1. Does it compile?
2. Do the tests pass, including edge cases I did not ask for?
3. Are there hidden network calls, file writes, or global state changes?
4. Is error handling explicit, or did it swallow failures?
5. Can I explain every branch?

If the answer to the last question is no, I either rewrite the section or ask the AI to explain its reasoning. Explanation is cheap; debugging a misunderstood abstraction is not.

## Measure one concrete thing

For a month, I tracked two numbers for small feature work: time from task start to first passing test, and number of review comments I left on my own diff before opening a pull request.

With AI in the loop, first passing test time dropped from roughly two hours to roughly forty-five minutes on boilerplate-heavy tasks. Review comments stayed about the same. That was the important result: the speed gain did not come from skipping review. It came from spending less time on scaffolding.

For algorithmic or unfamiliar-domain work, the gain was smaller. Sometimes it was zero. AI is good at producing plausible code in familiar territory; it is much less reliable when the problem requires a model of a system I have not internalized.

## The honest limitation

The biggest risk is false confidence. Generated code often looks finished. It has reasonable variable names, plausible comments, and a shape that passes a quick skim. That is exactly why it can waste time: I may accept an implementation that is 90 percent right and spend the remaining 10 percent hunting a subtle issue in production.

My mitigation is boring: small diffs, tests written before or alongside the change, and a rule that I never merge code I cannot debug. If I cannot reproduce the expected behavior locally, the AI output does not count as progress.

## A trade-off worth naming

AI can make me faster at producing code and slower at learning a codebase. When I generate a module I would have written by hand, I skip the friction that usually forces me to understand it. For long-term ownership, that is a bad trade.

So I use a simple rule: for code I expect to maintain for more than a month, I either write the first version myself or I rewrite the AI draft in my own style. For throwaway scripts, migrations, and test fixtures, I let it generate more freely.

## Where to start

Pick one repetitive task this week: converting API responses into types, writing test cases for a pure function, or generating a migration script. Use AI for that one task, keep the diff under 25
