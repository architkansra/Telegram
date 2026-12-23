# Developer productivity with AI

# I Cut My Coding Time in Half With AI — Then Added It Back Debugging

I was a Copilot skeptic for the first six months it existed. I tried it, watched it suggest garbage completions, turned it off, and went back to typing. Then a colleague showed me how he used it for test scaffolding, and I realized I'd been using it wrong the entire time.

This is what actually works after a year of daily use across three codebases.

## Where AI Earns Its Keep

**Boilerplate and scaffolding.** This is the single biggest win. When I'm setting up a new API route in Express with validation, error handling, and logging, I used to spend 15-20 minutes writing the same structural code I've written fifty times. Now I write the first three lines of the function signature, and Copilot fills in the pattern. I spend maybe 3 minutes reviewing and tweaking. That's a real 80% reduction on mechanical code.

**Test writing.** This is where I got the biggest surprise. I write a function, then tell Claude or Copilot Chat to generate unit tests with edge cases. It catches things I wouldn't have thought of — null inputs, empty arrays, unicode strings. I still review every test, but the coverage goes from 60% to 90% in ten minutes instead of an hour. The tests aren't perfect. Maybe 30% need meaningful edits. But the skeleton is there.

**Regex and SQL.** I've spent 20 minutes on a regex that converts camelCase to snake_case. AI nails it in seconds. Same with complex joins — I describe what I want in plain English, get a query, and usually only need to fix a column name. I save roughly 45 minutes per week on these two tasks alone.

**Documentation.** Writing JSDoc comments for 30 functions used to take a full afternoon. AI generates acceptable first drafts that I edit. Down to about 20 minutes.

## Where It Costs Me Time

Here's the honest part. AI makes me write more code faster, but not all of that code is good code.

**Over-trusting suggestions.** Early on, I accepted a Copilot completion for a date parsing function without reading it carefully. It looked right. It passed my tests. It shipped. Three weeks later, users in certain timezones reported off-by-one errors. The AI had used `getDate()` when it should have used `getUTCDate()`. A one-line fix that cost me a day of debugging because I didn't catch it at review time.

This is the trap. AI is confident. It writes clean-looking code. And clean-looking code is harder to scrutinize than obviously broken code.

**Context window amnesia.** When I'm working in a large codebase, AI tools don't know about my internal utilities, my naming conventions, or the fact that we already have a `formatCurrency` helper. They'll suggest importing a library instead of using what exists. I spend time refactoring AI-generated code to match codebase patterns. This partially negates the speed gain.

**The "looks right but isn't" problem.** Particularly with algorithms. AI can write a binary search that passes basic tests but fails on edge cases. I now have a rule: any AI-generated algorithmic code gets manually traced through at least three edge cases before I commit.

## My Actual Workflow

I don't use AI the way most tutorials suggest. Here's what works:

1. **I write the function signature and a comment describing intent.** Not a detailed spec — just enough for the AI to understand what I'm doing. Then I tab-complete.
2. **I review every single suggestion.** I read it like I'm reviewing a junior developer's PR. Not because AI is bad, but because I'm the one who deploys it.
3. **I use AI for tests, not for logic.** The most reliable use case. I write the implementation myself, then generate tests. This catches my bugs without introducing new ones.
4. **I use it as a rubber duck.** When I'm stuck on an architecture decision, I describe both options to Claude and ask for trade-offs. Half the time it confirms what I already suspected. The other half, it surfaces a consideration I missed.
5. **I never use it for security-critical code.** Authentication, authorization, encryption — I write these by hand. AI suggestions in these areas are too risky.

## Configuration That Actually Matters

If you're using Copilot or Cursor, three settings made the difference for me:

- **Turn off inline suggestions in test files.** They're distracting when you're writing test assertions by hand. Use chat for test generation instead.
- **Set your editor to show suggestions after 300ms, not immediately.** Immediate suggestions interrupt your thought process. A slight delay lets you finish your thought before the AI chimes in.
- **Add your project's README and architecture docs as context.** In Cursor, this means adding files to the `@docs` list. The AI's suggestions improve dramatically when it knows your conventions.

## The Real Productivity Math

Before AI, I spent roughly 6 hours per day writing code and 2 hours on overhead — setup, boilerplate, docs, tests. Now I spend about 3.5 hours writing code and 2.5 hours on overhead. Wait — that's not right. Let me rephrase.

Code writing went from 6 hours to 3.5. But I added 1.5 hours back in reviewing AI output, debugging subtle issues, and refactoring suggestions to match codebase patterns. Net gain: about 1 hour per day. That's significant over a year — roughly 250 hours — but it's not the "10x productivity" that gets advertised.

The bigger win is cognitive. I spend less time on mechanical work and more on architecture decisions, debugging complex issues, and talking to users. That's the real productivity improvement, and it doesn't show up in lines-of-code metrics.

## One Limitation I Can't Solve

AI is worse at context than it is at syntax. It can write a perfectly structured function that completely misunderstands the business logic. It doesn't know that "active users" in your system means "users who logged in within 30 days AND have a valid subscription." It will write code that checks one
