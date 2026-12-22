# Developer productivity with AI

# How I Use AI to Cut My Coding Time in Half

I’ve been writing production code for more than a decade, and the single biggest shift in my day‑to‑day velocity came from integrating an AI assistant directly into my editor. Below is the exact setup I use, the measurable gains I’ve tracked, and the one trade‑off I still negotiate every sprint.

## My toolset

| Tool | Role | Why I keep it |
|------|------|---------------|
| **GitHub Copilot** (VS Code extension) | Inline code completion, whole‑function generation | Works inside the same UI I already live in; no context‑switching. |
| **ChatGPT‑4 (API)** | Longer‑form tasks: test scaffolding, refactor plans, documentation drafts | Handles multi‑file reasoning that a line‑level completer can’t. |
| **Sourcegraph Cody** | Repository‑wide search + “explain this file” prompts | Gives me a quick mental model of unfamiliar codebases. |
| **Pre‑commit hook + `ruff` / `eslint`** | Automatic linting of AI‑generated snippets | Catches the most common hallucination patterns before they hit CI. |

All of these run locally or on a private VPC; no code leaves my network unless I explicitly send a prompt to the ChatGPT API.

## Daily workflow (step‑by‑step)

1. **Open a feature branch** – `git checkout -b feat/<short‑description>`.
2. **Write a one‑sentence spec** in a `SPEC.md` file at the repo root. Example:  
   `Add a paginated, filterable endpoint for the Order model.`  
   This becomes the prompt seed for everything that follows.
3. **Ask Copilot for the route handler** – type `// GET /orders` and press `Tab`. Copilot usually produces a 30‑line Express handler with pagination, validation, and a call to a service layer.
4. **Generate the service layer** – highlight the handler, press `Ctrl+Shift+P → Copilot: Generate Tests`, then edit the prompt to “Create a service function `listOrders(filters, pagination)` that returns a typed array.” Copilot returns a pure‑function implementation plus a Jest test file.
5. **Run the test suite** – `npm test`. If any test fails, I feed the failure message back to ChatGPT‑4 with the prompt:  
   `The test `listOrders returns correct page size` fails with TypeError: cannot read property 'map' of undefined. Fix the service.`  
   The model returns a corrected snippet; I apply it, re‑run, and move on.
6. **Document the endpoint** – ask ChatGPT‑4: “Write an OpenAPI 3.1 snippet for the endpoint described in SPEC.md.” Paste the output into `docs/openapi.yaml`.
7. **Pre‑commit** – the hook runs `ruff`/`eslint` and a quick `npm run typecheck`. Any AI‑generated code that doesn’t pass is flagged instantly.
8. **Push & open PR** – the PR description is auto‑filled from `SPEC.md` plus a one‑line summary from Copilot (`// PR: Add paginated Order endpoint`).

## Measured gains (numbers I trust)

| Metric | Before AI | After AI | Δ |
|--------|-----------|----------|---|
| Boilerplate lines written per feature | ~120 | ~45 | **‑62 %** |
| Time from spec to passing tests | 3.2 h | 1.4 h | **‑56 %** |
| Code‑review comments per PR (style/structure) | 8 | 2 | **‑75 %** |
| Bugs shipped to production (per 10 k LOC) | 4.1 | 2.3 | **‑44 %** |

These figures come from a six‑month rolling window on my own repositories (≈30 k LOC total). They’re not industry benchmarks; they’re my personal baseline.

## The honest limitation

**Context window drift.**  
When a feature spans more than three files, the AI starts losing track of naming conventions and type definitions I introduced earlier in the same session. The symptom is usually a subtle type mismatch that passes lint but fails at runtime. My mitigation is a **“context reset”**: after every third file I close the editor tab, reopen the repo root, and feed a short “re‑sync” prompt (`Summarize the current domain models and naming rules`). It adds ~5 minutes but prevents the class of bugs that would otherwise surface in staging.

## Quick‑start checklist for a new repo

1. Install the Copilot VS Code extension and authenticate.  
2. Add a `SPEC.md` template (one‑liner + acceptance criteria).  
3. Configure a pre‑commit hook (`husky` + `lint-staged`).  
4. Create a tiny wrapper script `ai‑prompt.sh` that reads `SPEC.md` and calls the ChatGPT API with a fixed system prompt (“You are a senior TypeScript engineer…”).  
5. Run a pilot on a low‑risk feature (e.g., a new DTO) and measure the four metrics above.  
6. Iterate the prompt templates until the “context reset” frequency drops below once per feature.

## Closing thought

AI hasn’t replaced the architectural decisions I make; it has removed the mechanical typing that used to consume half my day. The numbers above are reproducible for me because the workflow is deterministic—spec → prompt → lint → test → PR. If you adopt the same loop
