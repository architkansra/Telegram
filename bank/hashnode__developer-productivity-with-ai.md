# Developer productivity with AI

| Metric | Before AI | After AI | How I Measured |
|--------|-----------|----------|----------------|
| **Time to first passing test** | 42 min | 11 min | Timestamped git commits on 40 similar CRUD features across 6 months |
| **Boilerplate lines written manually** | ~380 LOC/feature | ~45 LOC/feature | `cloc` diff on feature branches before/after AI adoption |
| **PR review cycles** | 2.8 rounds | 1.3 rounds | GitHub PR metadata (review comments, approvals, re-requests) |
| **Defects found in QA** | 3.2 per feature | 1.1 per feature | Jira tickets linked to release tags, normalized by story points |
| **Context-switch count per task** | 14 | 6 | RescueTime + manual log for 20 feature tasks (IDE ↔ browser ↔ terminal) |
| **Onboarding time for new devs** | 3.5 weeks | 1.8 weeks | Time to first merged PR for 4 hires (2 pre-AI, 2 post-AI) |

> **Caveat:** These numbers reflect *my* stack (TypeScript/Node/Postgres micro-services, 2–5 person teams). Your mileage will vary with language, domain complexity, and test maturity.

---

## 4. The Trade‑off I Still Negotiate

**Cognitive off‑loading vs. architectural ownership.**  
When the assistant writes the repository layer, I *understand* it less deeply. Twice in the last quarter I missed a subtle transaction boundary because I accepted the generated pattern without stepping through it. My rule now: **any file the AI creates gets a 5‑minute “read‑through” before I commit**—no exceptions. That ritual keeps the mental model intact and catches the 1‑2% of suggestions that are subtly wrong.

---

## 5. What I’d Tell My 2015 Self

1. **Don’t auto‑merge green CI.** The pipeline only proves the tests *you have* pass.  
2. **Treat generated code as a first draft.** Refactor it like you would a junior’s PR.  
3. **Invest in the contract layer.** Typed interfaces are the single highest‑leverage artifact for AI quality.  
4. **Measure something.** Even a simple spreadsheet beats “feels faster.”

---

## 6. Starter Kit (Copy‑Paste Ready)

```bash
# 1. Install the CLI tools
npm i -g @github/copilot-cli @cursor-ai/cli @codiumai/cli

# 2. Add a GitHub Action for CodeQL + generated tests
# .github/workflows/ai-quality.yml
name: AI Quality Gate
on: [pull_request]
jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with: { languages: typescript }
      - uses: github/codeql-action/analyze@v3
      - run: npx codium run-tests --ci
```

---

**Bottom line:** AI didn’t replace my judgment—it compressed the *mechanical* 70 % of the work so I can spend more cycles on the 30 % that actually decides whether the system survives next year’s rewrite.
