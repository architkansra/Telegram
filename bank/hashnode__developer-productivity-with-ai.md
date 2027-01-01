# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend 40% of my day writing boilerplate, looking up syntax, and debugging stupid typos. Now it's closer to 15%. Here's exactly what changed, what tools I use, and where I still hit walls.

## The Setup That Actually Works

**Primary: Cursor (IDE)** — Not a plugin, the whole editor. The `Cmd+K` inline edit and `Cmd+L` chat replace 80% of my Stack Overflow trips. I keep it on `claude-3.5-sonnet` for reasoning-heavy tasks, `gpt-4o` for speed.

**Secondary: Zed + Copilot** — For when I need a lighter, faster editor. Copilot's next-edit prediction is surprisingly good at finishing repetitive patterns.

**CLI: `aider`** — For multi-file refactors. I run `aider --model sonnet --read-only-config` against my repo, give it a task like "extract the auth middleware into its own package," and it touches 12 files correctly about 70% of the time.

**Context management** — This is the force multiplier. I maintain a `.cursor/rules` file per project:

```
- Use React Query for server state, Zustand for client state
- API routes under /app/api, components under /components
- No default exports. Named exports only.
- Tests: Vitest + React Testing Library. Mock MSW for API.
```

Cursor reads this automatically. Aider picks it up with `--read-only-config`. The model stops guessing conventions and starts applying them.

## My Actual Workflow

### 1. Spec First, Code Second

I write a `SPEC.md` before touching code. Example:

```markdown
## Feature: Invoice PDF Generation
- Input: invoice ID (UUID)
- Output: downloadable PDF, filename: `invoice-{id}-{date}.pdf`
- Library: @react-pdf/renderer (already in deps)
- Must handle: missing logo, line items > 1 page, currency formatting (Intl.NumberFormat)
- Edge case: invoice not found → 404 page, not blank PDF
```

Then: `Cmd+L` → "Implement per SPEC.md." First pass is usually 85% there. I iterate with "Fix the page break on line items" or "Use the existing `formatCurrency` util from lib/utils.ts."

### 2. Test-Driven AI

I don't trust generated code without tests. My prompt pattern:

> "Write failing tests first for the `generateInvoicePdf` function. Cover: happy path, missing logo, multi-page line items, 404 case. Use our existing test utilities in `test/utils.tsx`."

Then: "Make tests pass." This catches hallucinated APIs immediately — like when it invented `pdf.saveAs()` instead of `pdf.toBlob()`.

### 3. Refactor in Small Batches

Big refactors fail. I break them down:

```
Batch 1: "Extract the `calculateTotals` function from Invoice.tsx into lib/invoice/calculations.ts. Add tests."
Batch 2: "Move the PDF styles into a separate styles.ts file. Keep the same API."
Batch 3: "Replace the inline currency formatting with the shared `formatCurrency` util."
```

Each batch is a separate commit. If batch 2 breaks something, I revert just that commit.

### 4. Debugging with Context

When something breaks, I paste the error + relevant files into chat:

```
Error: TypeError: Cannot read property 'map' of undefined
at InvoicePDF.tsx:47

Files:
- InvoicePDF.tsx (full)
- lib/invoice/calculations.ts (full)
- test/invoice.test.tsx (relevant test)
```

"Line 47 assumes `lineItems` is always an array. Fix the type and add a guard." Done.

## Concrete Time Savings

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| New React component (with tests, types, stories) | 45 min | 12 min | Boilerplate + test scaffolding |
| API route with validation + error handling | 30 min | 8 min | Zod schemas generated from types |
| Multi-file refactor (rename, move, update imports) | 60 min | 15 min | Aider handles import updates |
| Debugging obscure TypeScript error | 20 min | 5 min | Paste error + context |
| Writing regex / complex reduce / date logic | 15 min | 2 min | One-shot usually correct |

**Net result:** I ship roughly 2.3x more features per week. The bottleneck shifted from "writing code" to "reviewing code" and "deciding what to build."

## Where It Still Fails Me

**Architecture decisions.** I asked Cursor to "design a plugin system for our analytics dashboard." It gave me a reasonable-looking event bus with registration, but missed that we need lazy-loading, versioned plugins, and a sandboxed execution context. I spent 3 hours fixing the design — longer than writing it from scratch.

**Legacy codebases without tests.** On a 10-year-old Rails monolith with zero test coverage, AI generates plausible-looking code that subtly breaks business logic. Without tests to catch regressions, I'm afraid to accept changes. I end up writing the tests myself first, which defeats the speedup.

**Novel domain logic.** "Calculate the optimal delivery route for 50 packages with time windows, vehicle capacity, and driver shift constraints." AI suggests OR-Tools or a greedy heuristic. It doesn't know our specific constraints (e.g., "driver A refuses highway routes"). I still write the core algorithm.

**Security-sensitive code.** I never let AI write auth, encryption, or payment flows without line-by-line review. It once suggested `crypto.randomBytes(16)` for a session token — fine — but then `Math.random()` for a CSRF token in the same file. Inconsistent and dangerous.

## The Trade-Off I Accept

**I read more code than I write.** Reviewing AI output takes a different mental muscle. I catch subtle bugs — wrong error codes, missing null checks, performance anti-patterns — but it's cognitively different from authoring. Some days I feel like a code reviewer who occasionally types.

**Mitigation:** I limit AI-generated chunks to ~50 lines max. Larger diffs get split. I also keep a "trust but verify" checklist: run tests, check types, skim for hardcoded values, verify error handling matches our patterns.

## If You're Starting Today

1. **Pick one tool** — Cursor or Copilot + your current IDE. Don't juggle.
2. **Write a rules file** — Even
