# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control of It

I've been writing production code for over a decade, and the biggest shift in my workflow didn't come from a new language or framework. It came from learning where AI assistants actually help and, more importantly, where they quietly waste my time.

## Where AI Genuinely Saves Me Hours

The honest answer is that AI is terrible at architecture and excellent at typing. Once I accepted that split, my productivity jumped.

These are the tasks where I reliably get a speedup of two to three times:

- **Boilerplate and glue code.** Repository interfaces, DTO mappings, CRUD handlers, migration scripts. I describe the shape once and let the assistant fill in the predictable parts.
- **Writing tests after the fact.** I paste a function and ask for edge cases: null inputs, boundary values, concurrency. I still review every assertion, but drafting the skeleton is instant.
- **Explaining unfamiliar code.** When I inherit a module, I ask the assistant to summarize the data flow in plain language. It's wrong sometimes, but it gives me a starting map in minutes instead of hours.
- **Refactoring renames and mechanical transforms.** "Convert this callback-style function to async/await" is a task AI does well because the rules are strict.

Across a typical week of work, I estimate I save roughly six to eight hours on these mechanical tasks. That's not a marketing number; it's what I measured by tracking task time before and after I settled into a routine.

## The Workflow I Actually Use

I don't use one tool for everything. I split by strength.

**1. Inline completion for typing speed.** I use GitHub Copilot inside my editor. I treat it as autocomplete on steroids: short completions, one line to a few lines at most. The moment it suggests a whole function, I stop and read it carefully, because that's where subtle bugs hide.

**2. Chat for reasoning.** For debugging, I paste the stack trace and the relevant code into Claude or ChatGPT and ask: "What are the three most likely causes, ranked by probability?" I never ask it to "fix my code." I ask for hypotheses. Then I test them myself.

**3. A separate review pass.** Before any AI-assisted change ships, I read the diff twice. Once for correctness, once for style and naming. This step is non-negotiable. It costs me maybe fifteen minutes per pull request and has caught more bad suggestions than I can count.

**4. Tests as the safety net.** If I used AI to generate or modify logic, I add or update tests before merging. No tests, no merge. That single rule has saved me from at least a dozen regressions.

## Prompting Habits That Actually Work

Vague prompts produce vague code. These patterns have consistently given me better results:

- **Give constraints, not wishes.** Instead of "write a fast function," I say "write a function that runs in O(n) time, uses no extra allocations beyond the output array, and handles empty input."
- **Paste the surrounding context.** AI performs much better when it sees the types, the caller, and the error handling style already in use.
- **Ask for multiple options.** "Give me two approaches and the tradeoff between them" produces more honest answers than "give me the best approach."
- **Force it to flag uncertainty.** I end prompts with: "If you're unsure about any API or behavior, say so explicitly." This single line cuts down on confident hallucinations.

## The Honest Limitation

Here's the tradeoff nobody puts in the launch post: AI makes me faster at producing code and slightly worse at understanding it.

When I accept a suggestion without reading it deeply, I accumulate code I didn't really write. Three months later, debugging that code takes longer because I have no mental model of it. I've started measuring this by asking myself, "Could I explain this function to a junior developer right now?" If the answer is no, I slow down and rewrite it by hand.

The speed gain is real, but it's borrowed against future comprehension. My rule of thumb: use AI to accelerate the parts of the job I already understand deeply, and never let it substitute for understanding the parts I don't.

## Closing Thought

AI didn't make me a better engineer. It made me a faster typist with a very well-read intern. The engineering judgment still has to come from me. Keep that division clear, keep the review pass sacred, and the productivity gains compound. Drop the review pass, and the debt compounds instead.
