# AI workflows

# The AI Workflow Stack I Run on Three Projects at Once

I build software for three clients on any given week, and for a long time that meant context-switching between codebases, documentation, Slack threads, and meeting notes was eating about a third of my billable hours. I started wiring AI into specific bottlenecks rather than spraying chatbot prompts everywhere, and the result is a workflow stack that saves me roughly eleven hours per week. Here is exactly how it is structured, what each piece costs, and where it still falls apart.

## The Four Buckets

I divide my AI usage into four buckets: code, writing, meetings, and research. Each bucket has one primary tool and one fallback. I do not use a general-purpose chatbot as the default for any of them; the specialized tools are faster and more predictable.

**Code.** Primary tool is Cursor with Claude 3.5 Sonnet as the backing model. Fallback is a plain terminal with `aider` running GPT-4o. Cursor handles about eighty percent of my code tasks: inline edits, generating test scaffolding, and explaining unfamiliar modules in a codebase I have been away from for two weeks. I keep a `.cursorrules` file at the root of every project with three lines: the stack (e.g., "Next.js 14, Prisma, tRPC"), the test command ("pnpm test"), and the instruction "never edit files under `/generated`." That last rule alone saved me from a catastrophic overwrite on a client project where Prisma generates types into a folder that looks like source code.

The fallback, `aider`, is what I reach for when Cursor's context window gets confused by a large monorepo. `aider` works file-by-file, which sounds slower but actually produces cleaner diffs on multi-file refactors. I ran a side-by-side test on a 4,200-line migration from class components to hooks: Cursor finished in 47 minutes with 11 lint errors I had to fix manually; `aider` took 1 hour 12 minutes with 2 lint errors. I still prefer Cursor for speed but switch to `aider` when the diff touches more than eight files.

**Writing.** Primary tool is Claude (web interface) for long-form drafts: proposals, technical documentation, client-facing summaries. Fallback is ChatGPT for shorter pieces like Slack messages or commit messages, where the faster model response matters more than depth. My writing workflow has one hard rule: I never publish AI-generated text without rewriting the intro and conclusion myself. The middle sections can survive light editing, but AI intros are uniformly flat and AI conclusions are uniformly padded. I spend about five minutes rewriting those two sections and the piece reads like mine.

**Meetings.** Primary tool is Granola for transcription and structured notes. Fallback is a manual template I fill in during the call. Granola is the single highest-ROI tool in my stack. It joins the call, transcribes in real time, and produces a summary with action items. I tried Otter and Fireflies before settling on Granola; Otter's summaries were too verbose and Fireflies occasionally hallucinated attendee names. Granola is not perfect but the error rate is low enough that I spend roughly two minutes reviewing notes after a thirty-minute call instead of fifteen minutes writing them from scratch.

**Research.** Primary tool is Perplexity for factual lookups with citations. Fallback is a browser with DuckDuckGo and manual reading. Perplexity is useful for questions like "what are the current rate limits for the Stripe API" because it returns a sourced answer in seconds. I do not use it for opinion, architecture decisions, or anything where I need to understand trade-offs; those go to a human or to a long conversation with Claude where I can probe.

## The Glue: A Task Router

None of these tools talk to each other natively, so I built a small router in Python, about 120 lines, that sits between my task list and the tools. It reads a YAML file where I define tasks with a type tag:

```yaml
- title: "Refactor auth middleware"
  type: code
  project: client-a
  priority: high
- title: "Draft Q3 roadmap summary"
  type: writing
  project: client-b
```

The router maps `type` to the primary tool, opens the right project directory, and pre-loads the context file. It is not sophisticated. It does not schedule or prioritize. What it does is remove the thirty seconds of friction between "I want to work on this" and "the tool is open with the right context loaded." Multiplied across fifteen task switches per day, that is seven and a half minutes saved, which is small but compounds.

## The Numbers

Over four weeks of tracked time, the stack saved me approximately eleven hours per week. Breakdown:

- Code: 5 hours saved (mostly test scaffolding and unfamiliar-code explanation)
- Writing: 2 hours saved (drafts that need heavy editing but not from scratch)
- Meetings: 2.5 hours saved (transcription and note formatting)
- Research: 1.5 hours saved (factual lookups)

Cost is about $85 per month: Cursor Pro ($20), Claude Pro ($20), Granola ($18), Perplexity Pro ($20), plus `aider` with pay-per-token OpenAI usage averaging $5.

## The Honest Limitation

The stack breaks down on tasks that require understanding a system's behavior over time. When a bug only manifests under specific load or involves interaction between a frontend cache and a backend queue, none of these tools can observe the system. They can read the code, they can suggest fixes, but they cannot reproduce the failure. I spent three hours last month chasing a race condition that Claude confidently diagnosed as a missing `await` in a Promise chain; the actual bug was a stale closure in a React `useEffect` dependency array. The AI was plausible, confident, and wrong. For behavioral debugging, I still reach for `console.log`, a profiler, and patience.

The other limitation is cost creep. Each tool is individually reasonable, but the stack now costs more than my email and hosting combined. I audit the bill every two months and have cut tools twice: I dropped a separate AI code review service after realizing Cursor plus careful PR review caught the same issues, and I dropped an AI slide generator after deciding that slides are not a bottleneck worth automating.

## What I Would Do Differently Starting Over

I would start with one tool per bucket instead of experimenting with three. The switching cost between tools is real, and I wasted about two weeks early on comparing outputs when I should have been building. I would also write the `.cursorrules` file on day one for every project; retrofitting it onto existing projects is tedious and the benefits are immediate.

The stack
