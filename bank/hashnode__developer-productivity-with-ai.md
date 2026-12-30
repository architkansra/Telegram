# Developer productivity with AI

# The AI Setup That Actually Made Me Faster (And Where It Slowed Me Down)

I spent three months tracking how I use AI tools while coding. Not a survey. Not vibes. I logged every task, timed it, and compared against my own baseline from the previous quarter. The result: I shipped about 30% more code, but two specific workflows got worse. Here's what actually worked.

## What I Measured

I work on a mid-size SaaS product with a React/Next.js frontend and a Node/PostgreSQL backend. Roughly 40 hours of coding per week. I tracked two buckets:

- **Implementation tasks** — building features, fixing bugs, writing tests
- **Thinking tasks** — architecture decisions, debugging complex issues, code review

I used GitHub Copilot in VS Code, Claude via API for longer-form tasks, and Cursor for refactors. Each tool had a distinct job, and swapping their roles was the first mistake I corrected.

## Copilot for Autocomplete, Nothing Else

Copilot lives in my editor. That's its lane. I use it for:

- Boilerplate: component skeletons, route handlers, test setups
- Repetitive patterns: mapping over arrays, writing switch statements, Zod schemas
- Tab-completing imports and function signatures I've already half-typed

The rule I follow: if the completion is longer than about 15 lines, I reject it. Longer completions drift. They hallucinate imports, invent helper functions that don't exist, and introduce subtle type errors that take longer to fix than writing the code myself.

I measured this. My acceptance rate for Copilot suggestions under 10 lines is roughly 65%. Over 15 lines, it drops below 20%, and the debugging time eats the savings.

**Concrete win:** Writing a new API route with validation, auth middleware, and error handling. Before Copilot: ~35 minutes. With discipline: ~18 minutes. The difference is almost entirely boilerplate elimination.

## Claude for the Hard Thinking

I route anything requiring context to Claude through a structured prompt. Not "write me a feature." More like:

```
Context: [paste the relevant module, ~200 lines]
Problem: [specific bug or design question]
Constraints: [what can't change]
Output: [what format I want — options, code, or explanation]
```

The key is scoping. I never paste my whole codebase. I paste the file with the bug, the type definitions it depends on, and the test that's failing. Keeping context under ~1,000 lines keeps responses accurate and fast.

**Concrete win:** Debugging a race condition in a WebSocket reconnection handler. I'd spent two hours on it. Pasted the connection logic plus the failing test. Claude identified that I was attaching event listeners inside a reconnect callback without removing prior ones. Fixed in 20 minutes.

**Concrete loss:** I tried using Claude to generate an entire database migration with seed data. It produced plausible-looking SQL that created a column with the wrong type and missed a foreign key constraint. I didn't catch it until the staging environment failed. That was a four-hour detour. Lesson: AI writes the migration's *structure*, I write the *constraints and edge cases*.

## Cursor for Refactors

Cursor shines when the change is mechanical but spans many files. Renaming a convention, splitting a component, migrating from one library to another. I use its multi-file edit mode.

**Workflow:**
1. Describe the change in one sentence
2. Let Cursor generate the diff
3. Read every file it touched — this is the critical step
4. Run the test suite
5. Commit

Step 3 is non-negotiable. Cursor will confidently change a file's export name and forget to update the barrel file. It will update an import in three files and miss the fourth. The diff is usually 90% correct, but that last 10% is production-breaking.

**Concrete win:** Migrating 40+ components from CSS Modules to Tailwind. Manual estimate: two days. With Cursor: four hours of editing plus two hours of review and test fixes.

## Where It Slowed Me Down

Two areas. I want to be honest about them.

**1. Code review.** I started using AI to review PRs. It catches style issues and missing error handling, but it also generates false positives that I have to dismiss, and it misses architectural problems entirely. I found myself spending more time triaging AI comments than I would have spent just reading the code. I stopped using it for review. Human review is slower but more targeted.

**2. Greenfield architecture.** When I'm designing something new — choosing between approaches, deciding on data models — AI suggestions anchor me to familiar patterns. I'd ask "how should I structure this" and get a conventional answer that was fine but not optimal for my specific constraints. I now do architecture work with a whiteboard and a blank file, and bring AI in only after I have a rough structure.

## The Rule That Ties It Together

AI is a power tool, not an autopilot. The pattern that worked: **I decide what to build, AI accelerates the mechanical parts, I verify everything.** The moment I delegated a decision — architecture, schema constraints, review judgment — I paid for it later.

My concrete numbers after three months:
- Implementation velocity: up ~30%
- Bug rate in new features: roughly flat (slightly up, honestly)
- Time spent on boring code: down significantly
- Time spent on debugging AI mistakes: up, but still net positive

The honest limitation: AI tools are only as good as your ability to evaluate their output. If you can't read the code it generates and spot problems, you're not faster — you're just producing bugs at higher velocity. The skill that matters most isn't prompting. It's review.
