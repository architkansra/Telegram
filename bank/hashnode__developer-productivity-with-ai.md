# Developer productivity with AI

# How I Actually Use AI as a Developer (Without Losing My Edge)

I've been writing code professionally for long enough to remember when autocomplete meant "suggest the next token from your own project's symbols." AI-assisted coding is a different animal, and after folding it into my daily work across several projects, I have a clear picture of where it genuinely helps and where it quietly costs me.

This isn't a hype piece. It's the workflow I actually run, with the numbers I actually see.

## Where AI Saves Me Real Time

The biggest gains aren't in writing clever algorithms. They're in the unglamorous middle of every feature:

- **Boilerplate and scaffolding.** Generating a CRUD controller with validation, error handling, and a service layer takes me about 4 minutes of prompting and review instead of 45 minutes of typing. The code isn't perfect, but the shape is right.
- **Tests.** I paste a function and ask for edge cases I'd miss — null inputs, boundary values, async timing. Roughly 60% of generated tests survive unchanged; the rest need fixes. Still faster than starting from blank.
- **Regex and date parsing.** I haven't hand-written a complex regex in months. I describe the pattern in plain language, get a candidate, then run it against a small test corpus. Saves 10–20 minutes per incident.
- **Documentation and commit messages.** AI drafts the PR description from the diff; I edit for accuracy. Cuts review prep from ~15 minutes to ~3.

Across a typical week, that's a few hours back. Not 10x. Maybe 30–40% on the right tasks.

## The Setup I Actually Use

I keep it boring on purpose:

1. **Inline completion** (GitHub Copilot in VS Code) for line-level suggestions while I type. I accept maybe one in four suggestions; the rest I ignore or reject.
2. **Chat panel in the editor** for multi-line generation, refactors, and "explain this error" loops. I always include the file path and relevant snippet, not just a pasted fragment with no context.
3. **A separate browser tab** for deeper architectural questions or when I want a second opinion without polluting my editor history.

The single biggest productivity lever isn't the model — it's **context discipline**. When I give the tool the interface definitions, the failing test output, and the constraint ("must not add a dependency"), results jump from "rough draft" to "mergeable with edits."

## A Concrete Before/After

Last quarter I needed to migrate a payments module from callback-style handlers to async/await across ~1,200 lines. Manually, I estimated two days of careful, error-prone work.

With AI assistance: I fed it each handler file plus the existing test suite, asked for an async version preserving signatures, then ran tests and fixed the three places it got wrong (two mishandled error propagation, one dropped a timeout). Total: about 6 hours including review. The tests caught the regressions before they reached main.

That's the pattern: AI accelerates the mechanical translation; I own the correctness.

## Where It Bites Me

Here's the honest trade-off: **AI is confidently wrong in ways that look right.** The most expensive bugs I've shipped in the last year came from code that passed review because it *read* correct — plausible variable names, reasonable structure — but contained a subtle assumption about an API contract that didn't hold.

Specific failure modes I watch for:

- **Hallucinated methods.** It will invent a convenient helper that doesn't exist in the library version we pin. Compilation catches some; runtime catches others. Always verify against the actual docs for the pinned version.
- **Security shortcuts.** It loves to suggest `eval`, loose CORS, or SQL string concatenation that "works" in a demo. I treat any AI-generated security-adjacent code as untrusted until I've traced the data flow myself.
- **Over-reliance drift.** On days when I lean too heavily on generation, my own problem-solving atrophies. I've caught myself reaching for a prompt before I've even thought about the design. That's the real long-term cost.

## Rules I Actually Follow

1. **Never merge AI code I haven't traced.** If I can't explain every line to a teammate, it doesn't ship.
2. **Tests before trust.** Generated code gets tests; generated tests get a skeptical second pass.
3. **Small diffs.** I ask for one function or one file at a time, not whole features. Large generations hide mistakes in volume.
4. **Version-pin everything.** When asking about a library, I state the exact version. "Latest" produces answers for a version I may not be running.
5. **Keep a "manual first" hour.** At least once a day I solve a problem without AI first, then compare. It keeps my own instincts calibrated.

## The Bottom Line

AI hasn't made me a 10x developer. It's made the tedious 40% of my job faster, while leaving the hard 60% — design, debugging, judgment — exactly as human as before. The developers who get the most from it aren't the ones who prompt the most; they're the ones who review the hardest.

Used that way, it's the best tool I've added to my kit in years. Used carelessly, it's a liability generator with a friendly interface. The difference is entirely in how seriously you take the review step.
