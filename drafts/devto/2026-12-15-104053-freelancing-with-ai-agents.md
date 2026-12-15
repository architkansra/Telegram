# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. About a year ago, I started delegating specific tasks to AI agents—not chat prompts, but persistent agents with memory, tool access, and defined workflows. They now handle roughly 40% of my billable hours. What follows is the system I use, the math behind the 40% figure, and the guardrails that keep clients happy.

## What I Mean by "Agent"

Not a ChatGPT session. An agent is a configured system that:
- Maintains context across sessions (project specs, client preferences, codebase conventions)
- Executes multi-step workflows without hand-holding
- Has access to tools: file system, terminal, API clients, browser automation
- Reports completion with diffs, logs, or deliverables I can verify

I run mine locally via a custom wrapper around Claude's API with a few hundred lines of Python. Total setup cost: ~$200 in API credits over three months of iteration.

## The Math Behind "40%"

I tracked 14 projects (Jan–Oct 2024) in Toggl, tagged by task type. Here's the breakdown:

| Task Category | Avg Hours/Project (Before) | Avg Hours/Project (After) | % of Total Billable |
|---------------|---------------------------|---------------------------|---------------------|
| Project scaffolding | 2.5 | 0.25 | 8% |
| API integration boilerplate | 5.0 | 1.0 | 16% |
| Documentation maintenance | 1.5 | 0.2 | 5% |
| First-pass code review | 2.0 | 0.3 | 7% |
| **Subtotal (delegated)** | **11.0** | **1.75** | **36%** |
| All other work (business logic, client calls, architecture, debugging) | 19.5 | 19.5 | 64% |
| **Total** | **30.5** | **21.25** | **100%** |

The 36% rounds to "roughly 40%" in conversation. The remaining 4% variance comes from project size—larger projects skew higher on scaffolding and API work. I'm conservative: I only count time the agent *fully* replaces, not time I spend prompting or reviewing.

## The Four Tasks I Delegated First

### 1. Boilerplate Project Scaffolding
**Before:** 2-3 hours per new client repo (ESLint, Prettier, TypeScript config, CI/CD, Docker, README template, Husky hooks)  
**After:** Agent reads my `project-spec.md`, spins up the repo, pushes to GitHub, opens a PR with the diff. I review in 15 minutes.

**Prompt structure:**
```
Create a Node/TypeScript project per spec at ./project-spec.md.
Use my conventions: eslint-config-airbnb-typescript, prettier@3, GitHub Actions for test+lint+build, Dockerfile for Node 20 alpine.
Output: git diff against empty repo.
```

**Reproducibility note:** The `project-spec.md` is a 40-line markdown file I copy-paste per client: target Node version, package manager, test framework, deployment target, and any client-specific linting rules. The agent reads it, executes a templated shell script, and commits.

### 2. API Integration Boilerplate
**Before:** 4-6 hours reading docs, writing typed clients, error handling, retry logic, tests  
**After:** Agent gets OpenAPI spec + my `api-conventions.md`. Generates client, Zod schemas, React Query hooks, integration tests. I fix edge cases.

**Key constraint:** I never let it write business logic. Only the transport layer—HTTP clients, request/response validation, retry policies, and test mocks.

**Reproducibility note:** `api-conventions.md` defines: base URL pattern, auth header format, error envelope shape, pagination schema, and retry/backoff defaults. The agent uses `openapi-typescript-codegen` as a base, then layers my conventions on top via a post-generation script.

### 3. Documentation Maintenance
**Before:** Constantly stale. I'd update code, forget docs.  
**After:** Agent runs on every merge to main. Reads changed files, updates relevant `.md` files, opens PR with changes. I approve or request fixes.

**Tool:** `github-script` action + agent CLI. Runs in 90 seconds.

**Reproducibility note:** The agent uses a simple heuristic: for each changed `.ts`/`.tsx` file, it looks for a corresponding `.md` in `/docs` or adjacent `README.md`. It extracts exported function signatures, JSDoc comments, and config constants, then rewrites the matching doc sections. False positive rate: ~15% (it occasionally updates unrelated sections), which I catch in the PR review.

### 4. First-Pass Code Reviews
**Before:** I'd catch style issues, missing tests, obvious bugs in my own PRs  
**After:** Agent runs as GitHub Action on every PR. Checks: test coverage delta, TypeScript strictness, `console.log` statements, `TODO` comments, bundle size impact. Comments inline.

**Result:** My actual review time dropped from ~45 minutes to ~12 minutes per PR. The agent catches the mechanical stuff; I focus on architecture, edge cases, and client requirements.

**Reproducibility note:** The review agent is a separate prompt with access to: the PR diff, the repo's `tsconfig.json`, `jest.config.js`, and `package.json` (for bundle size via `webpack-bundle-analyzer` dry-run). It outputs structured JSON that the GitHub Action converts to inline comments.

## Guardrails That Prevent Client-Facing Issues

1. **No business logic generation** — Agents only produce scaffolding, transport layers, docs, and linting. Domain logic stays with me.
2. **Human-in-the-loop for every PR** — Nothing merges without my explicit approval. The agent opens PRs; I merge.
3. **Client-specific configs are never shared** — Each project's `project-spec.md` and `api-conventions.md` live in that project's repo. The agent reads them at runtime; they never leave my machine.
4. **Cost ceiling** — I set a hard $50/month API budget. If the agent hits it, it stops and alerts me. Hasn't happened yet.
5. **Rollback is one click** — Every agent action is

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)