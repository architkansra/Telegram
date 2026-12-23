# Developer productivity with AI

# How I Actually Use AI to Ship More Code (And Where It Breaks)

I've been pairing with AI tools for about two years now, and the honeymoon phase is long over. What's left is a boring, repeatable workflow that genuinely saves me time — plus a few failure modes I've learned to respect. This isn't a hype piece. It's what survives after the novelty wears off.

## The honest baseline

Before AI, I shipped roughly 400 lines of production code per day on a good day, across a TypeScript monorepo with React on the front and a Node API behind it. After settling into my current workflow, that number sits closer to 650. Not 10x. Not even 2x. About 1.6x, and only on days where the work is well-defined. I think that's the real number for most developers, and anyone promising more is selling something.

The gain isn't from generating more code. It's from generating less *wasted* code — fewer wrong turns, less staring at blank files.

## My actual stack

I use three tools, each with a distinct job:

- **Cursor** (with Claude Sonnet as the model) for in-editor edits and multi-file refactors
- **Claude** in the browser for architecture discussions and rubber-ducking
- **GitHub Copilot** inline for boilerplate and repetitive patterns

I don't use one tool for everything. Each has a sweet spot, and mixing them is half the productivity gain.

## The workflow that stuck

**1. Plan before typing.** I spend the first 10 minutes writing a plain-text spec in a scratch file: inputs, outputs, edge cases, done criteria. This is the single highest-ROI habit. When I skip it, AI amplifies my confusion instead of reducing it.

**2. Scaffold with Copilot, not Cursor.** For new files — a route handler, a Zod schema, a React component shell — I type the signature and let inline completion fill the obvious body. It's fast, it's local, and it doesn't interrupt flow.

**3. Complex refactors go to Cursor.** Renaming a concept across 15 files, migrating from one ORM to another, extracting a shared hook — these are where Cursor's multi-file edits earn their keep. I review the diff file by file. I never "accept all."

**4. Browser Claude for the unknowns.** When I'm choosing between two approaches (say, server-side vs. client-side pagination for a dataset that could hit 50k rows), I paste both options with constraints and ask for trade-offs. I don't ask it to write the code. I ask it to stress-test my reasoning.

## Concrete numbers from last quarter

- Refactoring a 2,400-line API module into feature folders: estimated 3 days solo, done in 1.5 days with Cursor
- Writing integration tests for 12 endpoints: ~6 hours with Copilot generating test scaffolds, ~14 hours without
- One full day lost to an AI-suggested dependency that turned out to be abandoned on npm — I didn't check the last commit date. Lesson learned.

## Where it breaks

**Hallucinated APIs.** This is the big one. AI confidently suggests methods that don't exist, especially on newer libraries or recent versions. My rule: if I haven't seen the method in docs or my own code, I verify before committing. Every time.

**Context drift in long sessions.** After 30+ minutes of back-and-forth in one chat, the model starts contradicting earlier decisions. I start a fresh thread with a summary of agreed decisions. Costs 2 minutes, saves 30.

**Over-confident large diffs.** AI will happily rewrite 400 lines when you asked for a 10-line fix. I've started asking explicitly: "Make the smallest possible change. Do not refactor surrounding code." That sentence alone cut my review time in half.

**Security blind spots.** AI suggests `eval`, unsafe SQL interpolation, and disabled CORS more often than it should. I run every AI-touched file through the same lint rules as human code, plus a dependency audit.

## The limitation I live with

AI is great at *implementing* decisions and terrible at *making* them. It can write the pagination code beautifully but won't tell you that your data model makes pagination a performance nightmare. The bottleneck in my work was never typing speed — it was knowing what to build and why. AI doesn't move that bottleneck. It just makes the implementation part faster, which means the decision part becomes the dominant constraint. That's a strange feeling: you ship more, but you also feel the weight of judgment more.

## If you're starting today

Don't adopt everything at once. Pick one task type that's repetitive and low-risk — writing tests, generating types from a schema, boilerplate components. Get good at prompting for that one thing. Measure before and after. Then expand. The developers I've seen burn out on AI are the ones who tried to replace their whole workflow in a weekend.

The tooling will keep changing. The skill underneath it — being precise about what you want, verifying what you get, and knowing when to stop — won't.
