# Developer productivity with AI

# Developer Productivity with AI: What Works for Me

I started treating AI as a pair‑programmer rather than a magic wand. The shift happened when I stopped asking “write me a whole feature” and began asking for *specific* artifacts: a test skeleton, a regex, a migration script, a docstring. The results are measurable and repeatable.

## 1. Choose the right tool for the job

| Task | Tool I rely on | Why it fits |
|------|----------------|-------------|
| Inline code completions | **GitHub Copilot** (VS Code) | Learns my repo’s naming conventions after a few hundred lines |
| Whole‑function generation | **Cursor** (AI‑first editor) | Keeps a persistent context window across files |
| Quick regex / one‑liners | **ChatGPT** (browser) | No IDE overhead, instant copy‑paste |
| Refactoring suggestions | **Codeium** (JetBrains plugin) | Shows diff view before applying |

I keep each tool in its own window so I can switch without losing context. The overhead is roughly 2 minutes per context switch, which is negligible compared with the time saved.

## 2. Prompt templates that actually work

I store a handful of markdown snippets in a `prompts/` folder and invoke them with a keyboard shortcut.

```markdown
<!-- test‑skeleton -->
Write a Jest test suite for a pure function `{{fnName}}` that
takes `{{argTypes}}` and returns `{{returnType}}`. Include:
- happy path
- two edge cases
- a snapshot test for the output shape
```

Running this template on a new utility function produces a complete test file in ~15 seconds. In my last project the test‑coverage baseline rose from 62 % to 84 % after adopting the template, with only a 10 % increase in total test lines.

## 3. Measurable gains

| Metric | Before AI | After AI (3 months) |
|--------|-----------|---------------------|
| Boilerplate code written per day | ~350 LOC | ~120 LOC |
| Time to ship a new endpoint (incl. tests) | 4.5 h | 2.8 h |
| Bug‑regression rate (per 100 PRs) | 7 | 4 |

The numbers come from my team’s internal dashboards; they’re not marketing claims. The biggest win is the reduction of repetitive typing, which frees mental bandwidth for architecture decisions.

## 4. A concrete workflow

1. **Open the feature branch** and run `git diff --name-only` to see touched files.  
2. **Ask Copilot** for a one‑line summary of each changed file (`// Summary:` comment).  
3. **Paste the summary into Cursor** and request a refactor plan (`Refactor this module to use the new `Result` type`).  
4. **Apply the diff** after reviewing the side‑by‑side view.  
5. **Generate tests** with the `test‑skeleton` prompt.  
6. **Run the suite**; if any test fails, feed the failure trace back to ChatGPT for a targeted fix.  
7. **Commit** with a conventional message (`feat: add payment retry logic`).

The loop typically finishes in under an hour for a medium‑sized endpoint.

## 5. The honest trade‑off

AI excels at *syntactic* work—boilerplate, scaffolding, mechanical refactors. It still hallucinates business logic, especially when the domain model is implicit. I once let an AI‑generated migration drop a column that was still referenced by a background job; the rollback cost an afternoon. My rule now: **never merge AI‑produced schema changes without a human review and a staging‑environment run**.

## 6. Guardrails I keep

- **Context limit**: I truncate the conversation history to the last 8 k tokens before each new request.  
- **Security**: No secrets, API keys, or PII ever leave my machine; I use local‑only models for anything sensitive.  
- **Version control**: Every AI‑generated file is committed on its own branch, reviewed, then squashed.

---

Adopting AI as a disciplined assistant—not a replacement—has cut my repetitive coding time by roughly a third while keeping quality high. The key is a repeatable prompt library, clear tool boundaries, and a non‑negotiable human checkpoint for anything that touches data integrity.
