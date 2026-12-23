# Developer productivity with AI

# How I Actually Use AI to Ship Faster (Without Losing My Edge)

I've been writing production code for about a decade, and I was skeptical of AI coding assistants for the first six months I had access to them. I assumed they'd make me lazy or produce code I'd regret. After a year of forcing myself to use them deliberately, my throughput on greenfield features roughly doubled, and my bug rate didn't change. This is the playbook I landed on.

## The Only Three Tasks I Delegate

I don't use AI as a junior developer. I use it as a very fast intern for three specific jobs:

1. **Boilerplate and scaffolding.** Route handlers, CRUD endpoints, DTOs, migration files, test fixtures. Anything where the shape is obvious and the creativity is zero.
2. **Exploration of unfamiliar APIs.** When I'm integrating a library I've never touched, I ask for a minimal working example with the exact version in my lockfile.
3. **Refactor drafts.** I paste a messy function and ask for three alternative implementations, then pick and rewrite.

Everything else I write myself. That boundary is what keeps the codebase feeling like mine.

## My Daily Setup

I keep it boring and tool-agnostic:

- **Editor autocomplete** (GitHub Copilot or Cursor) for inline completions. I accept maybe one in four suggestions. The ones I accept are mostly imports, repetitive conditionals, and loop bodies.
- **A separate chat window** (Claude or ChatGPT) for bigger questions. I paste context deliberately: the file, the error, the constraint. Never the whole repo.
- **A local prompt file** in each project: `.ai/context.md`. It holds the stack, the conventions, and three example files. I prepend it to every chat.

That last habit cut my re-prompting by roughly half. The model stops guessing my framework version and style preferences.

## The Workflow That Actually Saved Time

The biggest win wasn't autocomplete. It was a shift in how I start features.

Old way: read docs, sketch a plan, code for two hours, hit a wall, Google for an hour.

New way, roughly 40 minutes total:

1. Write a one-paragraph spec of the feature in plain English.
2. Ask the chat model to outline the implementation: files to touch, order of operations, edge cases. I read this as a junior's proposal and correct it.
3. Ask for the first file. Review line by line. Reject anything I wouldn't have written.
4. Ask for tests based on the same spec. Run them. Fix failures myself.
5. Repeat per file.

The reason this works: I'm still the reviewer, but I stopped being the typist for the boring parts. Reviewing is faster than typing when the draft is directionally right.

## Numbers From a Real Month

On a recent internal project (a billing dashboard with ~12 endpoints and a React frontend), I tracked my hours:

- Without AI, based on a similar past project: ~90 hours.
- With this workflow: ~42 hours.
- Bugs caught in code review: 4 without AI, 5 with AI. Roughly the same.
- Lines of code I personally typed: about 35% of the final codebase.

The bug count barely moved because I review AI output with the same strictness I'd apply to a pull request from a new hire. The time savings came almost entirely from not writing scaffolding.

## Prompting Rules That Survived

A few rules I follow religiously:

- **Give the constraint, not the answer.** Instead of "write a React component," I write "write a React component using our existing `useAuth` hook, no external libs, accessible keyboard nav, matching the style in `Button.tsx`."
- **Ask for the diff, not the file.** For refactors, "show only changed lines with context" keeps the output reviewable.
- **Force honesty.** I end most prompts with: "List anything you're unsure about." This surfaces hallucinated APIs before I waste time running them.
- **Version-pin everything.** "Use React 18.2, Tailwind 3.4." Unpinned prompts produce deprecated patterns.

## Where I Drew the Line

I stopped using AI for three things entirely:

- **Security-sensitive code.** Auth flows, token handling, SQL construction, permission checks. I write these by hand and have a teammate review. The cost of a subtle bug here is asymmetric.
- **Performance-critical paths.** Hot loops, query optimization, caching logic. AI optimizes for "looks reasonable," not "measured faster."
- **Anything I can't read.** If the output is in a language or framework I'm not fluent in, I don't merge it. I'll use it to learn, but I won't ship it.

## The Honest Trade-Off

Here's the thing nobody says out loud: my raw typing speed has gotten worse. After a year of delegating scaffolding, I'm slower at writing a CRUD endpoint from scratch than I used to be. The muscle memory atrophied in the boring places. I compensate by doing a "hand-written Friday" where I build one small feature with autocomplete off, just to keep the skill alive.

The trade-off I accept: I'm slower at the mechanical parts and faster at the parts that matter. Whether that's a net win depends on the project. For greenfield work with lots of scaffolding, absolutely. For a small hotfix in a familiar codebase, AI adds friction and I skip it.

If you try only one thing from this article, make it the `.ai/context.md` file per project. It's the lowest-effort, highest-return habit I've found, and it works with whatever tool you already use.
