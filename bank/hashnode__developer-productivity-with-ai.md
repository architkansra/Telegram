# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates more work than it solves.

## The Setup That Actually Works

I use Cursor as my daily driver with Claude 3.5 Sonnet for the heavy lifting. For quick completions, I keep Copilot enabled but set to "ghost text only"—no inline chat, no sidebar. The less context switching, the better.

My rule: AI writes the first draft. I write the second. I never accept a third.

## Where the Time Goes (And Comes Back)

**Boilerplate elimination: ~40% time savings**

Last week I needed a REST client with retry logic, exponential backoff, and request/response logging. Cursor generated 180 lines in 45 seconds. I spent 12 minutes reviewing, added two integration tests, and moved on. Before AI, that's a 90-minute task minimum.

**Test generation: ~60% time savings**

I feed the AI my implementation and ask for edge cases I missed. It catches null pointers, boundary conditions, and race conditions I'd forget. But—and this matters—I write the happy-path tests myself. The AI's happy paths are usually wrong in subtle ways.

**Refactoring assistance: ~30% time savings**

"Extract this 200-line function into three smaller ones with single responsibilities" works surprisingly well. "Modernize this codebase to use the latest patterns" does not. The former is mechanical. The latter requires architectural judgment.

## The Workflow That Keeps Me Honest

```
1. Write the function signature and docstring myself
2. Ask AI for implementation with specific constraints
3. Run tests immediately—don't read the code first
4. If tests pass, read the implementation
5. Rewrite anything I wouldn't have written myself
6. Add integration test for the real behavior
```

Step 3 is the gate. If I read before testing, I rationalize bad code. If tests fail, the AI gets one more try with my error message pasted in. After that, I take over.

## The Honest Trade-off

**I've lost some muscle memory for standard library APIs.**

Six months ago I could write a Python `asyncio.gather` with semaphore limiting from memory. Now I tab-complete and move on. When the AI hallucinates a parameter (it happens), I catch it in review—but I'm slower writing the same code from scratch on a plane without internet.

I accept this trade. The velocity gain compounds; the atrophy is manageable with occasional deliberate practice sessions.

## What I Don't Use AI For

- **Architecture decisions**: Service boundaries, data models, migration strategies
- **Security-sensitive code**: Auth flows, encryption, anything handling PII
- **Performance-critical paths**: Hot loops, database queries, memory management
- **Code reviews**: I read every line my teammates write. AI summaries miss intent.

## The Metric That Matters

I track "time from ticket pickup to first passing CI build." My six-month rolling average dropped from 4.2 hours to 2.1 hours. Code review throughput increased 35% because PRs are smaller—AI encourages incremental commits when you're not hand-typing every bracket.

But defect rate stayed flat. That's the number I watch. If it ticks up, I'll change the workflow.

---

**Bottom line**: AI is a power tool, not an autopilot. Treat it like a junior developer who types fast but needs senior supervision. Review everything. Test first. Keep the judgment calls for yourself.
