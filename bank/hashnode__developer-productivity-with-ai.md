# Developer productivity with AI

# How I Actually Doubled My Shipping Speed with AI (Without Losing Code Quality)

Most articles about AI coding tools read like press releases. This one isn't. I've been using AI assistants in my daily development work for a long stretch now, and I want to document what genuinely moved the needle, what was hype, and where I still have to be careful.

## The Setup That Actually Worked

I work primarily in TypeScript and Python across two codebases: a Next.js frontend and a FastAPI backend. My baseline before AI: roughly 4-5 meaningful PRs per week, each averaging 200-400 lines of changed code. After settling into a real workflow, that climbed to 9-11 PRs per week at similar size. Not double in code volume, but roughly double in *shipped* output because review cycles got shorter.

The tooling stack that stuck:

- **Cursor** for the IDE layer, specifically the composer mode for multi-file refactors
- **Claude** for architecture questions, RFC drafts, and rubber-ducking complex logic
- **GitHub Copilot** for inline autocomplete in files I already understand
- **Aider** for terminal-based edits when I'm SSH'd into a remote box
- **Continue** as the open-source fallback when I want everything local

The split matters. I don't use one tool for everything. Each has a failure mode, and matching tool to task is most of the productivity gain.

## Where AI Actually Saved Me Time

**Boilerplate and scaffolding.** This is the obvious one but it's bigger than people admit. When I need a new Zod schema mirroring a Prisma model, or a Pydantic model from a JSON sample, or a React form with controlled inputs, AI gets me to 90% in seconds. The last 10% is real judgment: field naming, edge cases, validation messages. But 90% of the typing is gone.

**Test generation.** I write the function, then prompt "write pytest cases covering the happy path, empty input, and the three edge cases in these comments." I get 6-8 tests. Maybe two are wrong. I fix them. Total time: 3 minutes instead of 15. Over a week that's hours.

**Refactoring mechanical changes.** Renaming a concept across 40 files, updating import paths after a restructure, converting a callback-style API to async/await. These are tasks where the AI is faster *and* more accurate than me, because I make typos in find-and-replace.

**Explaining unfamiliar code.** Dropping a 200-line function I didn't write and asking "what does this do, and what are the risks if I change the retry logic?" gets me oriented in 30 seconds instead of 10 minutes of reading.

## Where It Was Hype

**Greenfield architecture.** "Build me a SaaS auth system" produces something that looks right and falls apart on the third edge case. I've learned to never let AI make structural decisions without a written spec first. If I can't describe the data flow in three sentences, the AI can't either.

**Performance optimization.** AI suggestions for performance are confidently wrong about 60% of the time. It'll suggest memoization where the bottleneck is I/O, or recommend caching without considering invalidation. I profile first, then ask AI to implement the specific fix I've identified.

**Anything touching money or security.** I read every line. No exceptions. The AI is a drafting assistant here, not a decision-maker.

## My Actual Workflow

This is the part that took me months to settle on.

1. **Spec first.** I write 5-10 lines describing what I'm building and the constraints. Even if it's just a comment block at the top of the file.
2. **Generate the skeleton.** Let AI produce the structure, types, and obvious boilerplate.
3. **Review the diff carefully.** This is where most people lose the benefit. I read every generated line the first time. After a few weeks on a codebase, I learn which patterns it gets right and which it doesn't, and I skim those.
4. **Write tests myself, then let AI extend them.** I write the first 2-3 tests by hand to set the style and intent. Then AI generates the rest.
5. **Commit small.** AI makes it easy to produce large diffs. Resist. Smaller commits mean smaller reviews and easier rollbacks.

## The Numbers

I tracked this for six weeks using my commit history and a simple spreadsheet:

- Time to first working prototype on a new feature: 4.2 hours → 1.6 hours
- PR review time from teammates: dropped slightly, because diffs got cleaner (I was more willing to refactor when it was cheap)
- Bugs introduced per 1000 lines: essentially unchanged (1.8 → 1.7), which surprised me. I expected worse.
- Time spent on documentation: went up, because AI made writing docs cheap enough that I actually do it now

## The Honest Limitation

Here's the trade-off nobody mentions: **AI makes me slower at the things that require deep understanding.**

When I use AI to generate code I don't fully understand, I accumulate "comprehension debt." The code works, tests pass, but six weeks later when a bug appears in that module, I have to re-learn what I wrote. I've had to implement a personal rule: if I can't explain a generated block line-by-line in plain English, I either rewrite it by hand or spend the time reading it until I can. This costs me maybe 20% of the time I saved. Net still positive, but the headline numbers are misleading without this caveat.

The second limitation is context windows. On large codebases, the AI loses track of constraints established in other files. I've started maintaining a `CONTEXT.md` file at the repo root with the invariants the AI keeps forgetting: auth rules, naming conventions, which services are deprecated. I paste relevant sections into prompts. It's manual and annoying, but it's the difference between helpful and hallucinated output.

## Tools I Tried and Dropped

- **Tabnine** — fine, but Copilot's autocomplete is better and I already pay for it
- **Amazon CodeWhisperer** — decent for AWS-specific code, irrelevant otherwise
- **Replit Ghostwriter** — great in Replit, useless outside it
- **Generic chat (ChatGPT web)** for code — works, but copy-pasting between browser and editor breaks flow. IDE-integrated beats it every time

## What I'd Tell a Junior Developer

Don't start with AI. Write code by hand for your first year. You need to build the mental models that AI is now papering over. Once you can write a CRUD endpoint, debug a memory leak, and read a stack trace without help, AI becomes a multiplier. Before that, it's a crutch that hides gaps you can't afford to have.

For everyone else: the productivity gain is real, but it's 80% workflow discipline and 20
