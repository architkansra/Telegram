# Developer productivity with AI

# How I Use AI to Keep My Development Flow Uninterrupted

I’ve been writing production code for more than a decade, and the single biggest shift in my day‑to‑day work has been the integration of AI‑assisted coding tools. Below is the exact workflow I rely on, the tools I’ve settled on after trial and error, and the one trade‑off I still negotiate every sprint.

---

## 1. Choose a single “primary” assistant and stick with it

| Tool | Why it stays in my toolbox | How I invoke it |
|------|---------------------------|-----------------|
| **GitHub Copilot** (VS Code extension) | Consistently high‑quality suggestions for the languages I use most (TypeScript, Go, Python). | `Ctrl+Alt+\\` to open the inline suggestion panel. |
| **Cursor** (IDE fork) | Handles multi‑file refactors and test generation without leaving the editor. | `Cmd+K` → “Refactor this module”. |
| **Tabnine** (local model) | Runs completely offline, useful when I’m on a plane or in a restricted network. | Enabled by default; no extra keystrokes. |

**Rule:** I never run more than one assistant simultaneously on the same file. Multiple suggestion streams create noise and increase the chance of accepting a hallucinated snippet.

---

## 2. Define a “prompt‑first” habit for new modules

When I start a fresh file—whether it’s a React component, a Go handler, or a SQL migration—I write a **single comment** that describes the *intent* and the *constraints*:

```ts
// ✅  Create a typed wrapper around the Stripe Checkout Session API
//    - Accepts `priceId` and `customerEmail`
//    - Returns a `sessionUrl` string
//    - Throws `StripeError` on any non‑2xx response
//    - Must be fully covered by unit tests
```

Then I press the assistant’s shortcut. The model produces a skeleton that respects the comment’s contract about 85 % of the time. I only need to adjust naming conventions or add a missing import.

**Result:** ~30 % fewer keystrokes for boilerplate, and the generated code already follows the project’s linting rules because the comment forces the model to respect the existing style guide.

---

## 3. Let the AI write the *first* test, then invert the loop

1. **Generate** a test file from the implementation comment (`Cmd+K → “Write unit tests for this file”`).  
2. **Run** the test suite (`npm test` / `go test ./...`).  
3. **Iterate**: if a test fails, I ask the assistant to *explain* the failure (`Cmd+K → “Why does this test fail?”`). The explanation often points to a missing edge case I hadn’t considered.  
4. **Commit** the passing test *before* touching the production code again.

This “test‑first, AI‑assisted” loop has cut my bug‑regression rate from ~12 % to ~4 % on the last three projects (measured by post‑release hot‑fix count).

---

## 4. Use AI for *refactoring* only after a green test suite

Refactoring is where the assistant shines, but only when the safety net is solid.

```bash
# 1. Ensure all tests pass
npm test   # or go test ./...

# 2. Ask for a specific refactor
#    Example prompt in Cursor:
#    "Extract the Stripe client initialization into a singleton service
#     and inject it via constructor."
```

The assistant produces a diff. I review the diff line‑by‑line, run the tests again, and only then merge. In practice, this reduces the time spent on large‑scale restructures from **2–3 days** to **4–6 hours**.

---

## 5. Automate repetitive documentation with a single command

I keep a `docs/` folder that mirrors the source tree. A small npm script runs the assistant in batch mode:

```json
// package.json
{
  "scripts": {
    "gen:docs": "cursor-cli generate-docs --src src --out docs --prompt \"Write a concise JSDoc for each exported function, include param types, return type, and a one‑sentence description.\""
  }
}
```

Running `npm run gen:docs` updates every public API comment in ~30 seconds. I still skim the output for tone, but the bulk of the work disappears.

---

## 6. The honest limitation: **context window drift**

Even with the best tools, the model’s *effective* context window shrinks when the codebase grows beyond ~2 k lines in a single session. After that point:

* Suggestions become generic (e.g., “add error handling”) instead of project‑specific.
* Hallucinated imports appear more often.

**My mitigation:**  
- Split large features into **independent packages** (each < 1.5 k lines).  
- Use **explicit import statements** in the prompt comment (see step 2) to force the model to stay grounded.  
- When the drift shows up, I close the file, reopen it, and re‑prime the assistant with the comment block.

This trade‑off means I spend a few extra minutes on project scaffolding, but it prevents the subtle bugs that arise from blindly accepting out‑of‑scope suggestions.

---

## 7. Quick checklist before I push

| ✅ | Action |
|----|--------|
| 1 | All tests green (`npm test` / `go test ./...`). |
| 2 | Lint passes (`npm run lint` / `golangci-lint run`). |
| 3 | No “TODO” comments left in generated code. |
| 4 | Documentation script executed (`npm run gen:docs`). |
| 5 | Commit message follows the conventional format (`feat: …`, `refactor: …`). |

If any item fails, I pause and address it—no “I’ll fix it later” commits.

---

### TL;DR

1. **Pick one primary AI assistant** and disable the rest for a given file.  
2. **Write a concise intent comment** before you ask for code.  
3. **Generate tests first**, then let the assistant explain failures.  
4. **Refactor only on a green suite**; review diffs manually.  
5. **Batch‑generate docs** with a single script.  
6. **Watch the context window**; split codebases to keep suggestions relevant.

Following this loop has taken my average feature‑lead time
