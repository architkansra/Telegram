# Developer productivity with AI

# I Shipped 40% More Features After Changing How I Use AI — Here's the Exact Setup

Last year I tried three different AI coding assistants before realizing the tool wasn't the problem. My workflow was. I was treating AI like a faster Stack Overflow instead of a second pair of hands. Once I changed that mental model, my output genuinely jumped.

This is what I changed, what it actually cost, and where it still breaks.

## The 80/20 of AI Coding Tools

I've used GitHub Copilot, Cursor, Claude in the terminal, and ChatGPT in a browser tab. The specific tool matters far less than I expected. What matters is *where* in the pipeline the AI sits.

The biggest gains came from three placements:

1. **Boilerplate generation inside the editor** — Copilot autocomplete for tests, CRUD endpoints, migration files. Roughly 35% of my keystrokes became accepting suggestions rather than typing.
2. **A separate chat window for design** — I keep a browser tab open for architecture questions, refactor plans, and "explain this codebase to me" sessions. Not autocomplete. Conversation.
3. **Terminal agent for mechanical tasks** — renaming across a monorepo, updating imports, generating changelogs from git log.

Mixing these up (using autocomplete for architecture, or chat for boilerplate) is where people get frustrated. Match the tool to the task's shape.

## My Weekly Workflow, Step by Step

**Monday planning (45 min):** I dump the week's tickets into a chat and ask for a risk-ranked implementation order. Not because the AI knows better than me, but because articulating the reasoning forces me to think about dependencies. I keep the output. It becomes my spec.

**Per-feature loop:** Before writing code, I paste the relevant file and ask: "What's the smallest change that satisfies this ticket without touching shared state?" The answer is usually right. When it's wrong, it's wrong in a way that reveals my own blind spot.

**Tests first, always:** I write the test description in plain English, then let autocomplete fill the implementation. I review every generated assertion. This sounds slow. It's actually faster than writing tests by hand because I'm only verifying, not composing.

**Friday cleanup:** I run a lint pass and ask the chat to summarize the week's commits into a release note draft. Edit for tone. Done.

## Measuring It Honestly

I tracked four numbers across a three-month stretch:

- **Cycle time** (ticket start to PR merge): dropped from 4.2 days to 2.5 days
- **Review rounds per PR:** dropped from 2.1 to 1.3
- **Self-reported "stuck time"**: from ~6 hours/week to ~2
- **Bugs escaping to production:** unchanged

That last number is the important one. AI did not make my code more correct. It made me faster at producing the same quality. The correctness still comes from tests and review.

## The Honest Limitation

Here's the trade-off nobody puts in the headline: AI suggestions are confidently average. They optimize for "looks like typical code," which is fine for boilerplate and dangerous for novel logic. I caught three subtle bugs in a month where the suggestion compiled, passed the first test, and was still wrong — an off-by-one in a pagination boundary, a race condition in a cache invalidation, a swallowed error in a retry loop.

My rule now: **AI writes the shape, I own the edge cases.** Every generated function gets a manual pass for boundaries, nulls, concurrency, and error paths. That pass takes 3-4 minutes per function. It's the price of the speed.

The other cost is cognitive. Reviewing AI output is *more* tiring than writing code, because you're constantly asking "is this right?" instead of "what's next?" By Friday afternoon my review accuracy drops. I now batch AI-heavy work Monday through Thursday and leave Fridays for review and cleanup only.

## If You're Starting Today

1. Pick one tool. Don't evaluate five. Copilot for autocomplete, or Cursor for the editor experience. Either is fine.
2. Use it for tests and boilerplate for two weeks before touching anything architectural.
3. Track cycle time, not lines of code. Lines of code is a vanity metric and AI will inflate it.
4. Keep a "wrong suggestion" log. Patterns emerge. Mine taught me to distrust suggestions involving dates, timezones, and floating point.

The productivity gain is real. It's also narrower than the marketing suggests. You'll ship faster on the parts of your job that were already mechanical, and you'll still need your full attention on the parts that aren't.

That's a good deal. Just don't confuse it for magic.
