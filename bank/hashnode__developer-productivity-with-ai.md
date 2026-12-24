# Developer productivity with AI

# I Ship 3x More Features Since I Stopped Treating AI Like a Search Engine

I've been building software professionally for about twelve years. For most of that time, my workflow looked the same: think about the problem, open documentation, write code, debug, repeat. AI coding assistants changed that — but not in the way I expected.

The first six months I used one, I treated it like a faster Stack Overflow. I'd type a question, get a snippet, paste it, tweak it. It saved me maybe 10% of my time. I almost stopped using it. Then I changed my approach, and the numbers flipped: I now ship roughly three times the features I did before, with the same hours and the same bug rate.

Here's what actually worked.

## The Shift: From "Answering" to "Pairing"

The breakthrough was realizing the AI isn't a search engine — it's a pair programmer who types very fast but has no context about my codebase. When I started treating it like a junior developer who needs direction rather than an oracle that delivers answers, everything changed.

Concretely, that meant I stopped asking "how do I do X" and started describing the full context of what I was building. Instead of:

> "Write a function to validate email addresses"

I'd write:

> "I'm building a signup flow in a Next.js app using Zod for validation. The email field needs to reject disposable domains, accept internationalized addresses, and return a structured error object the form can render. Write the validator and the corresponding test cases."

The second prompt gets me code I can actually merge. The first gets me a regex I'll spend an hour debugging.

## My Daily Workflow (With Real Numbers)

Here's what a typical day looks like now, with approximate time spent per task:

**Morning — Scaffolding (45 min instead of 3 hours)**

I describe the feature in a structured prompt: data model, API contract, edge cases, constraints. The AI generates the boilerplate — route handlers, TypeScript types, database migrations, basic tests. I review every line, but reviewing takes a fraction of writing from scratch.

For example, adding a new "audit log" table with CRUD endpoints, pagination, and soft-delete took about 40 minutes last week. The same feature took me roughly 4 hours a year ago. The difference isn't just speed — it's that the AI doesn't forget to add the `deleted_at` column to the index, which I absolutely would have forgotten.

**Midday — The Hard Part (Still mine)**

This is where I spend most of my actual thinking time. Architecture decisions, tricky business logic, performance-sensitive queries, security boundaries. The AI is genuinely bad at these, and I've learned to stop asking it to solve them.

What I *do* use it for is rubber-ducking. I'll explain my approach out loud (well, in text) and ask it to poke holes:

> "I'm considering using a Redis sorted set for the rate limiter instead of the current token bucket. Here's why: [reasons]. What am I not thinking about?"

It's surprisingly good at finding the edge case I missed. The answer is often wrong in specifics, but the question it raises is usually worth investigating. This alone has caught three production bugs before they shipped.

**Afternoon — Tests and Refactoring (90 min instead of 4 hours)**

This is where AI shines brightest for me. I write the implementation by hand for anything non-trivial, then have the AI generate tests. The key is giving it the *intent* not just the code:

> "These tests should verify that the discount function applies exactly one discount (never stacked), rounds to 2 decimal places, and throws if the total goes negative. Generate the test suite using our existing Jest setup and match the style of these existing tests: [paste 2 examples]"

I still review and fix roughly 20% of the generated tests. Common issues: missing edge cases around null values, and tests that pass for the wrong reason. But 80% is a massive win.

**End of Day — Documentation and PRs (30 min instead of 90)**

I feed it the diff and ask for a PR description with context, testing notes, and a summary of changes. I also have it draft the changelog entry. I edit both heavily, but starting from a draft is faster than starting from blank.

## The Tools I Actually Use

I've tried most of the major options. Here's what stuck:

- **Cursor** for in-editor work. The "apply edit" feature where it can modify multiple files is the killer feature. I use it probably 80% of the time.
- **Claude** for complex reasoning tasks — architecture discussions, debugging gnarly issues, writing detailed specs. Its longer context window matters when I'm feeding it a whole module.
- **GitHub Copilot** for inline completions when I'm in "flow state" writing familiar code. It's faster than Cursor for tab-complete on boilerplate.
- **A local script I wrote** that feeds our API docs and internal conventions into the context. This is honestly the biggest multiplier — generic AI doesn't know our patterns, but with 2,000 tokens of context about our conventions, the output quality jumps dramatically.

I've stopped using ChatGPT for coding. Not because it's bad, but because the others have better integration with my actual workflow. Your mileage will vary.

## Five Rules I've Internalized

1. **Never accept code you don't understand.** If I can't explain why a line exists, it doesn't get merged. I've caught security issues and subtle bugs this way.

2. **Always provide context.** The AI has zero memory of my codebase between sessions. Every prompt starts with: what I'm building, what stack I'm on, what constraints exist, and what "done" looks like.

3. **Review like it's a junior's PR.** The AI writes confident code that looks correct. I read it with the same skepticism I'd apply to a first-time contributor's pull request.

4. **Use it for breadth, not depth.** Generating 15 test cases: great. Solving a distributed systems problem: no. The boundary is roughly "would I be annoyed doing this by hand?" If yes, delegate. If no, think.

5. **Track your own metrics.** I log time spent per task type weekly. Without measurement, you can't tell whether the AI is actually helping or just making you feel productive. I was surprised to find my debugging time stayed flat — the AI helps me write code faster but doesn't reduce the debugging burden. That's a real limitation I've accepted rather than fixed.

## The Honest Trade-Off

Here's the thing nobody tells you: AI-assisted development shifts where your time goes, it doesn't eliminate it. I write code faster. I review code longer. Net win, but only if I actually do the review.

The second trade-off: my codebase is
