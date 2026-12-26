# Developer productivity with AI

# How AI Changed My Daily Workflow as a Developer — 18 Months of Real Numbers

I started using AI assistants for coding in a serious way when I moved to a small team building a SaaS product. No dedicated tooling budget, no enterprise license — just me, trying to figure out whether these tools actually make me faster or just make me feel faster.

Here is what happened after 18 months of daily use, with specific workflows, tools, and the honest costs.

## Where AI Genuinely Saves Me Time

### Boilerplate and scaffolding

I build in TypeScript and Node. For any new service or endpoint, I still need the same structural code — route handlers, input validation schemas, error wrappers, config loaders. I used to copy-paste from my last project and adapt. Now I describe what I need in plain language and get a working skeleton in one pass.

Concretely: I asked for a new webhook handler with signature verification, retry logic, and a dead-letter queue pattern. What I got took about 4 minutes to review, 2 minutes to adapt to our internal types, and saved me roughly 45 minutes of manual writing. That is a real 8x speedup for this category of work.

I run this through the Claude API directly using a small script rather than a chat interface. The prompt lives in a file called `prompts/scaffold.md` in my repo, and I pass in context like our naming conventions and error-handling patterns.

### Code review before I open a PR

Before submitting any pull request, I paste the diff into an AI assistant and ask for a review focused on three things: logic errors, missing edge cases, and naming clarity. It catches maybe 60% of what a human reviewer would catch on the first pass — not security vulnerabilities or architectural concerns, but the kind of thing like an off-by-one error in a pagination loop or a variable named `data` that holds something entirely different.

This has reduced my first-round review comments from reviewers by about 40%. My teammates notice fewer trivial issues in my PRs now.

### Debugging unfamiliar codebases

When I join a codebase I have never seen — or return to after weeks away — I use AI to explain specific functions or trace logic flow. I paste a function and ask "what happens if the input array is empty?" or "where does this value originate?" It is not always correct, but it gets me 80% of the way to understanding a code path in a fraction of the time it would take me to trace manually.

I measured this informally: tasks that used to take me a full afternoon of reading and testing now take me about 3 hours. Not a dramatic reduction, but enough to matter over a week of work.

## Where AI Does Not Help (or Makes Things Worse)

### Architecture decisions

I asked an AI to evaluate two approaches for handling real-time notifications — WebSocket vs. SSE with polling fallback. The response was technically competent but generic. It described trade-offs that any documentation would describe. It did not account for our specific infrastructure, our team's familiarity, or our operational constraints. I wasted 20 minutes reading a well-written answer that did not actually help me decide.

Architecture requires context that lives in people's heads, in Slack threads, and in production incidents. AI does not have access to that.

### Complex multi-file refactors

I tried using AI to help with a refactor that touched 14 files — renaming a domain concept and updating all usages, including tests, type definitions, and migration scripts. The AI handled individual file changes reasonably well but missed cross-file dependencies. It updated a type definition but did not notice that three test files constructed mock objects using the old shape. I spent more time verifying its changes than I would have spent doing the refactor myself with good find-and-replace tooling.

### Anything involving our proprietary logic

The more specific and internal a problem is, the less useful AI becomes. Our billing calculation engine has business rules that no training data could contain. I stopped asking AI about our domain-specific logic early on because the responses were confidently wrong in ways that took time to catch.

## My Current Setup

Here is what I actually run day-to-day:

- **Inline code suggestions:** GitHub Copilot for autocompletion within my editor. This is the highest ROI tool in my stack — small, constant improvements that compound. I accept roughly 30% of suggestions, but even the ones I modify save keystrokes.

- **Chat-based assistance:** Claude via API for scaffolding, review, and debugging. I use a custom script rather than the web interface because I can pipe in file contents directly and keep prompts version-controlled.

- **Documentation generation:** I use AI to generate JSDoc comments and README sections from function signatures and usage examples. I review every line before committing, but it removes the "I know what this does but writing it down feels tedious" friction.

- **Test generation:** For utility functions with clear inputs and outputs, AI generates test cases that cover edge cases I might not think of. I typically get 5-8 test cases from a prompt, use 3-4 of them, and add 1-2 domain-specific cases myself.

## The Honest Trade-Off

My raw output has increased — I ship more code per day than I did before. But my depth of understanding in some areas has decreased. I used to read every line I wrote carefully because I was writing slowly. Now I move fast enough that I sometimes merge code without fully internalizing what it does. Twice now I have had to debug issues in code I wrote with AI assistance 30 minutes earlier and could not explain from memory.

The mitigation I found: after merging any AI-assisted PR, I spend 5 minutes reading through the diff again without the AI in context. Just me and the code. This catches the cases where I accepted something I did not truly understand.

## What I Would Tell Someone Starting Now

Start with inline suggestions (Copilot or equivalent) because the learning curve is near zero and the time savings are immediate. Add chat-based assistance for scaffolding and review once you are comfortable with the inline tool. Do not expect AI to replace your judgment — it replaces your typing, not your thinking.

Keep prompts in version control. Treat AI outputs like code from a junior developer: useful, fast, and in need of review before they go to production.

The productivity gain is real. It is not magic. It comes from removing specific categories of friction — and being honest about which categories those are for your particular work.
