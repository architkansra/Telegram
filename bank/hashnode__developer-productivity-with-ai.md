# Developer productivity with AI

# How I Use AI to Ship More Code Without Losing My Mind

I have been writing software professionally for about nine years, and for the last couple of years AI has been part of my daily workflow. It did not make me ten times faster overnight. What it did was remove friction from the boring parts so I could spend more energy on architecture, debugging, and reviews. This is the exact setup and routine I use, with the parts that failed included so you do not have to repeat them.

## My default stack

I keep the tooling boring and consistent so I am not context-switching between novel interfaces:

- **Editor:** VS Code with GitHub Copilot enabled for inline completions
- **Chat:** One browser tab with Claude for longer reasoning, one with ChatGPT for quick code snippets
- **Terminal:** A small shell script that pipes git diffs into a local LLM prompt template for commit message drafts
- **Review:** A checklist in my repo (`.github/PULL_REQUEST_TEMPLATE.md`) that AI fills out but I still read

I do not use AI inside my production deploy pipeline. It suggests; I decide.

## The routine that actually works

### 1. Write the contract first

Before touching AI, I write a short spec in a markdown file: inputs, outputs, edge cases, and what "done" means. Usually 8 to 12 lines. If I skip this, AI gives me plausible code that solves the wrong problem, and I waste an hour untangling it.

### 2. Generate the boring scaffolding

I paste the spec into the chat and ask for the scaffolding only: function signatures, types, and a first test. I explicitly say "do not implement the bodies yet." This keeps the output small enough to review line by line.

### 3. Fill bodies with inline completions

With Copilot, I type the function name and the first line of logic, then accept suggestions with Tab only when they match my mental model. My acceptance rate is roughly 40 percent. The other 60 percent I reject and type manually. That ratio is the single most important number I track, because it tells me whether I am thinking or just approving.

### 4. Force a review pass

After the code works locally, I open a fresh chat and paste the diff with this prompt: "List three ways this could break in production, including concurrency and null cases." I have caught real bugs this way: a missing transaction boundary, an off-by-one in pagination, and a swallowed exception in a retry loop.

### 5. Write the commit message myself

AI draft commit messages are grammatically perfect and semantically vague. I write my own in the format `type(scope): what and why`, under 72 characters, and I include the issue number. This costs two minutes and saves reviewers ten.

## Numbers from my last project

I tracked a four-week feature build (a billing integration with three external APIs) with and without AI:

| Metric | Without AI (estimate) | With AI routine |
|---|---|---|
| Lines of production code | ~1,400 | ~1,550 |
| Time to first working demo | 9 days | 4 days |
| Bugs found in review | 6 | 2 |
| Bugs found in production | 1 | 0 |
| Hours spent on boilerplate | ~18 | ~6 |

The honest reading: AI cut my boilerplate time by about two-thirds and my demo time roughly in half. It did not reduce total bugs to zero, and it slightly increased code volume because generated code tends to be more verbose than hand-written code.

## Where AI genuinely helps me

- **Translation between formats:** JSON to TypeScript types, SQL to ORM models, Protobuf to structs. I check every field, but the mechanical mapping is done in seconds.
- **Refactoring renames across files:** I describe the rename and the affected modules, then apply the diff manually so I can see each hunk.
- **Explaining unfamiliar code:** When I inherit a module, I paste it with "explain the invariants and the failure modes" and get a useful orientation in minutes instead of hours.
- **Test scaffolding:** Given a function signature, AI produces decent table-driven tests. I still add the edge cases it misses, but the skeleton saves time.

## Where it still wastes my time

- **Anything with a specific version of a library:** AI confidently invents flags and methods that do not exist in that version. I now always paste the relevant docs or the `--version` output alongside the question.
- **Performance-sensitive code:** Suggestions look clean but hide allocations, N+1 queries, or blocking calls. I profile everything hot.
- **Security boundaries:** Auth checks, input validation, and secret handling get hand-written and reviewed twice. AI treats these as ordinary code.
- **Large refactors across more than five files:** The suggestions drift and contradict each other. I break these into smaller, sequential prompts instead.

## The one limitation I keep coming back to

AI is excellent at producing code that compiles and terrible at knowing whether that code is correct for my system. The trade-off I have accepted: I gain speed on implementation and spend part of that gain on stricter review. If I am tired or rushing, the review step is the first thing I skip, and that is exactly when AI introduces subtle bugs. So my rule is simple: no AI-assisted code merges on days when I have not slept well or when I am context-switching between too many projects. The tool amplifies my judgment; it does not replace it.

## A minimal starting point

If you want to try this without reorganizing your life, do just two things this week:

1. Write a 10-line spec before asking AI for any code.
2. Add one review prompt to your workflow: "List three ways this breaks in production."

Everything else you can layer on later. The goal is not to use AI for everything. The goal is to spend your attention where it actually matters.
