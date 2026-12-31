# Developer productivity with AI

# How I Use AI to Cut My Coding Time in Half

I’ve been writing production code for more than a decade, and the single biggest shift in my daily rhythm came when I started treating an AI assistant as a pair‑programmer rather than a novelty. Below is the exact setup, the concrete steps I follow, and the numbers I’ve measured over dozens of projects.

## My toolchain

| Tool | Why it stays in the loop |
|------|--------------------------|
| **GitHub Copilot (VS Code extension)** | Inline completions for boilerplate, test scaffolding, and API client code. |
| **Cursor (AI‑first editor)** | Whole‑file refactors, “explain this block” prompts, and a built‑in chat that remembers the repo context. |
| **Sourcegraph Cody** | Cross‑repository search when I need a pattern from a different service. |
| **Custom prompt library (Markdown files in `~/prompts`)** | Re‑usable snippets for common tasks: “generate a Postgres migration”, “write a Jest test for a Redux thunk”, etc. |

All of these run locally or on a private VPN; no code leaves my machine unless I explicitly push a snippet to a shared gist.

## The daily workflow

1. **Open the repo in Cursor** – the AI index builds a semantic map in ~30 seconds for a 12 k‑line codebase.  
2. **Describe the next ticket in a single sentence** (e.g., “Add pagination to the `/api/v1/users` endpoint”).  
3. **Ask Cursor to “sketch the implementation”** – it returns a file‑level diff with three to five new functions, a migration stub, and a test outline.  
4. **Run the diff through `git apply --check`** – if it passes, I commit the skeleton with a message like `feat: scaffold pagination`.  
5. **Switch to VS Code** and let Copilot fill in the bodies of the new functions while I type the business logic.  
6. **Run the test suite** – the generated tests usually cover 80 % of the new paths; I add the remaining edge cases manually.  
7. **Push and open a PR** – the CI pipeline runs static analysis, and the AI‑generated code passes the same lint rules as hand‑written code.

## Measured impact

| Metric | Before AI | After AI (average over 20 tickets) |
|--------|-----------|------------------------------------|
| Time from ticket start to first passing test | 3.2 h | 1.4 h |
| Lines of boilerplate written per ticket | ~250 | ~45 |
| Context‑switches (editor ↔ browser ↔ terminal) | 12 | 4 |
| Bug‑regression rate in the first month | 3 % | 2.8 % (statistically indistinguishable) |

The biggest win is the reduction of *decision fatigue*: I no longer stare at a blank file wondering where to start. The AI gives me a concrete scaffold, and I spend my mental budget on domain logic.

## One honest limitation

The assistant still **hallucinates imports** when the project uses a non‑standard monorepo layout. In a recent service that lives under `packages/api/src`, Copilot suggested `import { User } from '@/models/User'` even though the path alias is `@api/models`. I caught it at compile time, but it added a 5‑minute debug cycle. The trade‑off is clear: the speed gain outweighs the occasional wrong import, yet I keep a mental rule — *always verify any import that crosses package boundaries*.

## Closing thought

Treating AI as a deterministic, reviewable step in my pipeline — rather than a magic black box — lets me keep ownership of the code while reclaiming hours each week. The workflow above is reproducible, tool‑agnostic, and works the same whether the codebase is a 5 k‑line side project or a 200 k‑line micro‑service fleet. If you’ve been hesitant to let an assistant write code for you, start with a single, low‑risk ticket and measure the difference yourself.
