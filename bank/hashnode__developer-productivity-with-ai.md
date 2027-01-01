# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates more work than it solves.

## The Setup That Actually Works

I run a local-first workflow with **Cursor** as my primary editor, **Ollama** serving **CodeLlama-34B** for offline completions, and **GitHub Copilot** for the rare times I need cloud context. My `.cursorrules` file is 240 lines of project-specific conventions: naming patterns, error-handling requirements, test structure, and the exact TypeScript configs we use at work.

This matters because generic AI suggestions follow generic patterns. My codebase doesn't.

## Where the Time Actually Goes

**Boilerplate elimination: ~40% time savings**

I stopped writing:
- React component scaffolding with proper TypeScript interfaces
- API route handlers with Zod validation schemas
- Database migration files with up/down functions
- Test file structures with proper mocking setup

A typical feature branch now starts with me describing the data flow in a comment block, then hitting Tab three times. The AI generates 80% of the structural code. I review, fix the 20% that's wrong (usually business logic edge cases), and move on.

**Refactoring across files: ~60% time savings**

Last month I renamed a core type from `UserProfile` to `AccountContext` across 47 files. Cursor's multi-file edit got 44 of them right. The three it missed were dynamic imports and a generated GraphQL schema—I caught those in review. Manual find-and-replace would've taken two hours with inevitable misses. This took twelve minutes.

**Debugging unfamiliar code: ~50% time savings**

When I inherit a legacy service, I paste the main module into the chat and ask: "Walk me through the data flow from request to response, highlighting side effects." The explanation saves me hours of tracing through callbacks. I still verify the critical paths myself, but I start with a map instead of a flashlight.

## The Workflow That Keeps Me Honest

**Rule 1: AI writes structure, I write decisions**

Every `if` statement, every business rule, every error message—I write those. The AI handles the ceremony around them.

**Rule 2: One prompt, one review cycle**

I don't iterate with the AI. I prompt once, get the output, and review it like a PR from a junior dev. If it needs more than two fixes, I rewrite that section myself. Iterating with AI teaches it my preferences poorly and wastes my time.

**Rule 3: Tests are my verification layer**

Every AI-generated function gets a test written by me. Not generated—written. The act of writing the test forces me to understand the edge cases the AI missed. I've caught three production bugs this way that the AI's own tests would've passed.

**Rule 4: Commit messages document the "why"**

My commits read: "Add payment retry logic with exponential backoff—AI generated initial structure, I added circuit breaker and idempotency key handling." Six months from now, I'll know exactly which parts to audit.

## The Honest Trade-off

**My code reviews take longer.**

When I write everything myself, I know every line. When AI generates 60% of a PR, I have to read it more carefully than my own code because the errors are subtle—wrong nullability assumptions, missing edge cases in validation, off-by-one errors in pagination logic. I spend 30% more time reviewing but 50% less time writing. Net win, but the review burden shifts.

I also lose some muscle memory. Three months ago I could write a Redux slice from memory. Now I'd need to check the pattern. For throwaway code that's fine. For core infrastructure I maintain, I force myself to write it manually once a quarter.

## What I Won't Let AI Touch

- Database schema design (wrong normalization decisions cascade)
- Authentication/authorization logic (security boundaries need human intent)
- Performance-critical hot paths (AI doesn't know your specific bottlenecks)
- Public API contracts (breaking changes cost more than the time saved)

## The Numbers After Six Months

| Metric | Before | After |
|--------|--------|-------|
| Feature cycle time | 6.2 hrs | 2.8 hrs |
| Bugs per 1k lines | 4.1 | 3.7 |
| Code review time | 45 min | 58 min |
| New hire onboarding | 3 weeks | 10 days |

The bug rate dropped slightly because I catch more in review. Onboarding dropped because new devs use the same AI setup and the `.cursorrules` file encodes tribal knowledge.

## Start Small

Don't rewrite your workflow. Pick one repetitive task this week—maybe writing test mocks or API validation schemas. Write a prompt that produces exactly what you need. Save it. Use it again. Build from there.

The goal isn't to write less code. It's to spend your cognitive budget on the decisions that actually matter.
