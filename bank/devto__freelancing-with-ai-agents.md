# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Development Work

I didn't set out to build an AI workforce. I set out to stop doing the parts of freelancing that don't pay well—writing boilerplate, debugging other people's CSS, converting Figma specs to Tailwind, writing the same CRUD endpoints for the tenth time.

Six months in, four specialized agents handle roughly 40% of my billable hours. Here's the stack, the workflow, and where it still falls short.

## The Agent Roster

**Agent 1: Spec-to-Code (Frontend)**
- Input: Figma JSON export + component library docs
- Output: React + TypeScript + Tailwind components, Storybook stories, basic a11y
- Tools: GPT-4o via API, custom prompt chain with few-shot examples from my actual component library
- Time saved: 3–4 hours per feature screen

**Agent 2: API Scaffold (Backend)**
- Input: OpenAPI spec or Postman collection
- Output: Express/Fastify routes, Zod validation, Prisma models, integration tests
- Tools: Claude 3.5 Sonnet, a 200-line prompt template I've refined over 30 projects
- Time saved: 2–3 hours per resource

**Agent 3: Legacy Debugger (Maintenance)**
- Input: Error logs + repository access (read-only via GitHub App)
- Output: Root cause hypothesis + minimal fix PR
- Tools: GPT-4o with 128k context, fed the last 50 commits and relevant file tree
- Success rate: ~70% on first try for TypeScript/Node codebases under 50k LOC

**Agent 4: Docs & Changelog (Overhead)**
- Input: PR diffs + commit messages
- Output: Updated README sections, CHANGELOG entries, API docs (OpenAPI)
- Tools: Local Llama 3.1 70B via Ollama—runs on my M3 Max, zero API cost
- Time saved: 30–45 minutes per release

## The Actual Workflow

I don't "prompt engineer" in the chat interface sense. Each agent runs as a GitHub Action triggered by labels.

```
# .github/workflows/spec-to-code.yml
on:
  issues:
    types: [labeled]
jobs:
  generate:
    if: contains(github.event.label.name, 'agent:frontend')
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Pull Figma spec
        run: node scripts/pull-figma.js ${{ github.event.issue.body }}
      - name: Run agent
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
        run: node agents/spec-to-code/index.js
      - name: Open PR
        uses: peter-evans/create-pull-request@v6
        with:
          branch: agent/frontend/${{ github.event.issue.number }}
          title: "[Agent] ${{ github.event.issue.title }}"
```

The issue body contains the Figma frame URL and component library version. The agent pulls the spec, generates code, runs `npm run lint && npm run typecheck`, and opens a PR. I review, request changes via review comments (which the agent reads and acts on), and merge.

Same pattern for the others. The backend agent watches for `agent:backend` labels on issues with an OpenAPI spec attached. The debugger watches for `agent:debug` on bug reports with reproduction steps. The docs agent runs on every merged PR to `main`.

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg. feature screen (FE) | 5.2 hrs | 1.8 hrs |
| Avg. CRUD resource (BE) | 3.5 hrs | 1.2 hrs |
| Bug triage + fix (simple) | 2.1 hrs | 0.6 hrs |
| Release docs | 45 min | 5 min (review) |
| **Effective hourly rate** | $180 | **$310** |

The rate calculation: same client rates, fewer hours billed per deliverable, but I take on more projects simultaneously. Net monthly income up ~35% with roughly the same calendar hours.

## The Honest Limitation

**Agents cannot make product decisions.**

They implement *exactly* what you specify. If the Figma spec has a mobile breakpoint that breaks at 375px, the agent codes it faithfully. If the OpenAPI spec says `userId: string` but the database uses UUIDs, the agent generates a validation error at runtime. If the bug report says "dashboard slow" without a profile, the debugger guesses.

I learned this the hard way on a client project last quarter. The agent generated a beautiful paginated table component. The client needed virtualized scrolling for 10k+ rows. The spec didn't say. I billed two extra hours fixing it—hours the agent *would have saved* if the spec had been complete.

Now I require a "decision checklist" on every issue before the agent runs:
- [ ] Responsive behavior defined for all breakpoints
- [ ] Empty/error/loading states specified
- [ ] Data types match database schema
- [ ] Performance constraints noted (row count, payload size, latency budget)

The agent is a power tool. It amplifies precision. It does not replace judgment.

## What I'd Tell My Past Self

1. **Start with one agent.** I built four in parallel and spent three weeks debugging prompt chains instead of shipping. Pick your highest-volume, most-repeatable task. Automate that first.

2. **Invest in evals.** Each agent has a test suite of 20–30 real tasks from past projects. Run it on every prompt change. Without evals, you're guessing whether "be more concise" broke the TypeScript types.

3. **Keep humans in the loop for review.** The agents open PRs. I review every line. The 30% failure rate on the debugger means I catch hallucinated imports, wrong error codes, fixes that mask symptoms. The review takes 10–15 minutes vs. 2 hours writing from scratch.

4. **Local models for overhead, API for core.** The docs agent runs on my laptop. Zero latency, zero cost, total privacy. The code generators need the reasoning depth of frontier models—worth the $0.03–0.08 per task.

5. **Version your prompts like code.** My prompt templates live in `/agents/*/prompt.md` with git history. When something breaks, I bisect the prompt, not the model.

## The Stack in One Diagram
