# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates more work than it solves.

## The Setup That Actually Works

I run Cursor as my daily driver with Claude 3.5 Sonnet as the default model. For architectural decisions, I switch to GPT-4o in a separate chat window. Local models via Ollama handle boilerplate when I'm offline—Llama 3.1 70B runs acceptably on my M2 Max with 64GB RAM.

My `.cursorrules` file is the single highest-leverage file in my workflow. It contains:

```
- Always use TypeScript strict mode
- Prefer composition over inheritance
- Write tests in Vitest with React Testing Library
- Follow the existing project's error handling pattern (Result<T, E> types)
- Never generate mock data in tests—use factories
- Components must accept a `className` prop for styling flexibility
```

This eliminates 80% of the back-and-forth where the AI produces code that technically works but violates project conventions.

## Where AI Gives Me 3x Speed

**Test generation** is the biggest win. I write the test file structure with `describe` blocks and empty `it` statements describing the behavior I want. Then I highlight the file and prompt: "Implement all tests following the existing patterns in `__tests__/utils.test.ts`." What took 45 minutes now takes 12.

**API client generation** from OpenAPI specs. I run `openapi-typescript-codegen` against our backend spec, then have Cursor clean up the generated types and add our standard interceptors for auth refresh and error normalization. Saves two hours per new service integration.

**Refactoring large files**. I recently split a 1,200-line React component into six focused components with custom hooks. I fed the original file to Claude with: "Extract the data fetching logic into a custom hook, the rendering logic into presentational components, and keep the main component as pure orchestration. Preserve all existing behavior." Review time: 20 minutes. Manual refactor would've been three hours with regression risk.

**SQL query optimization**. Paste a slow query + `EXPLAIN ANALYZE` output, ask for index suggestions and rewritten query. Works about 70% of the time. The other 30% it suggests indexes that already exist or misses partition pruning opportunities.

## Where AI Slows Me Down

**Complex business logic with many edge cases**. I tried having AI implement a subscription billing engine with proration, trial extensions, grace periods, and dunning flows. After three iterations of fixing subtle bugs in the generated code, I deleted it and wrote it myself in 90 minutes. The AI didn't understand the domain invariants well enough to get the state transitions right.

**Codebase navigation in large monorepos**. Cursor's `@codebase` context works well up to ~50k lines. Beyond that, it hallucinates file paths and imports. I still use `grep` and my own mental map for anything cross-package.

**Debugging production issues**. AI can suggest hypotheses, but it can't correlate logs, metrics, and traces the way I can. I've wasted hours chasing AI-suggested root causes that were red herrings.

## The Honest Trade-off

**I ship faster but understand less of the code I didn't write.**

When I generate a feature end-to-end, I can't explain the implementation details in a code review without re-reading the generated code carefully. This bites me during on-call rotations when something breaks at 2 AM and I need to trace through unfamiliar logic fast.

My rule now: AI writes the first draft. I must be able to rewrite any generated function from memory before I consider it "my code." If I can't, I rewrite it manually. This adds ~30% time back but keeps my mental model accurate.

## My Daily Workflow

1. **Morning**: Review PRs manually—no AI assistance. Keeps my context fresh.
2. **Feature work**: Write failing tests first. Use AI to implement. Review every line.
3. **Refactoring**: AI handles mechanical transformations. I handle architectural decisions.
4. **Documentation**: AI drafts README updates and inline comments from my bullet points. I edit for accuracy.
5. **End of day**: Commit messages via `git commit -v` with AI summarizing the diff. I verify before pushing.

## Tools I Actually Pay For

- **Cursor Pro** ($20/mo) — worth it for the `@codebase` context and inline editing
- **GitHub Copilot** ($10/mo) — better inline completions in VS Code when I'm not in Cursor
- **Raycast AI** ($8/mo) — quick questions without context switching
- **Ollama** (free) — local fallback, no network dependency

Total: ~$38/month. My employer covers it, but I'd pay personally—the time savings on just one feature per month covers the cost.

## What I'd Tell My Past Self

Don't try to automate everything. Use AI for the mechanical 70% of coding: boilerplate, tests, type definitions, documentation, straightforward refactors. Keep the 30% that requires domain judgment, architectural thinking, and debugging intuition.

The goal isn't to write less code. It's to spend your cognitive budget on the decisions that actually matter.
