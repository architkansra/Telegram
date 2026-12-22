# Developer productivity with AI

# Boosting Developer Productivity with AI‑Assisted Coding

I’ve spent the last few years integrating AI‑powered assistants into my daily workflow, and the impact has been measurable. Below is a practical rundown of the tools I use, the concrete steps I follow, and the one trade‑off I still wrestle with.

---

## 1. Toolset that stays in my toolbox

| Tool | Primary Use | Why it stays |
|------|-------------|--------------|
| **GitHub Copilot** (VS Code extension) | Inline code completions, whole‑function scaffolding | Works directly in the editor I already use; supports >30 languages |
| **Cursor** (AI‑first IDE) | Refactoring, test generation, multi‑file edits | Handles larger context windows (up to 100 k tokens) without leaving the IDE |
| **Tabnine** (local model) | Offline completions for proprietary codebases | Runs locally, no code leaves the machine |
| **Sourcegraph Cody** | Cross‑repo search + AI explanations | Useful when I need to understand unfamiliar internal libraries |

I keep all four installed because each shines in a different scenario. Copilot is my default for rapid prototyping; Cursor takes over when I need to restructure a module across several files; Tabnine protects IP‑sensitive repos; Cody shines during onboarding to a new codebase.

---

## 2. A repeatable workflow that saves ~2–3 hours per week

1. **Define the task in a single sentence** – e.g., “Add pagination to the `/api/users` endpoint.”  
2. **Open a scratch file** and type the sentence as a comment.  
3. **Trigger the assistant** (Copilot: `Ctrl+Enter`; Cursor: `Cmd+K`).  
4. **Accept, edit, or reject** the first suggestion. I usually keep ~70 % of the generated skeleton and rewrite the business logic myself.  
5. **Run the test suite** (or spin up a quick integration test). If the test fails, I paste the error back to the assistant and ask for a fix.  
6. **Commit the change** with a conventional commit message (`feat: add pagination to users endpoint`).  
7. **Push and open a PR** – the CI pipeline runs the full suite; any flaky failures are fed back into step 5.

**Numbers:** In a typical two‑week sprint I close ~12 tickets. Without AI I averaged 4 hours per ticket (design + code + test). With the workflow above the average drops to ~2.5 hours, a ~38 % reduction. The biggest win is the *first‑draft* generation; the review‑and‑test loop stays roughly the same length.

---

## 3. Concrete prompt patterns that work for me

| Goal | Prompt template (copy‑paste) |
|------|------------------------------|
| **Generate a new function** | `// TODO: implement a function that <description> in <language>` |
| **Refactor for readability** | `// REFACTOR: simplify the following code while preserving behavior` |
| **Write unit tests** | `// TEST: generate comprehensive unit tests for the function above using <test framework>` |
| **Explain a legacy snippet** | `// EXPLAIN: what does this block do? Assume I’m new to the codebase.` |
| **Create a migration script** | `// MIGRATION: write a DB migration (PostgreSQL) to add column <name> <type> to table <table>` |

I keep a snippet file with these templates; they reduce the cognitive load of “how do I ask the model?” and produce consistently useful output.

---

## 4. The honest limitation: context drift on large refactors

When a change touches more than ~5 files, the assistant’s context window starts to lose track of earlier decisions. I’ve seen it:

* Rename a variable in file A, then forget the new name in file C.  
* Introduce a helper in file B, then re‑implement the same logic in file D.

**Mitigation:** I break large refactors into *atomic* PRs (≤3 files each) and feed the assistant a short “project‑level” summary at the start of each PR. The summary lives in a `AI_CONTEXT.md` file at the repo root:

```markdown
# AI Context – User Service Refactor
- New DTO: `UserProfileDto` (fields: id, name, email, createdAt)
- Pagination params: `page`, `size` (default 20)
- All DB calls go through `UserRepository` (no raw SQL)
```

Before each new PR I prepend this file to the prompt. It keeps the model aligned without blowing the token budget.

---

## 5. Quick sanity‑check checklist before merging

- [ ] All generated code passes the existing test suite.  
- [ ] No secret keys, tokens, or PII appear in the diff.  
- [ ] The PR description references the `AI_CONTEXT.md` version used.  
- [ ] A human reviewer has verified business‑logic correctness (AI can’t replace domain knowledge).  

---

## 6. Bottom line

AI assistants have become a **force multiplier** for the mechanical parts of coding—boilerplate, scaffolding, test stubs, and repetitive refactors. They shave off a solid chunk of time, but they still need a **human guardrail** for architecture decisions, security reviews, and the inevitable context drift on bigger changes. Treat the model like a fast junior developer: give it clear, scoped tasks, review its output, and you’ll consistently ship faster without sacrificing quality.
