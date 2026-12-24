# Freelancing with AI agents

# How I Use AI Agents in My Freelance Work (Without Letting Them Replace Me)

I've been freelancing full-time for about three years, and for the last year I've treated AI agents as junior coworkers rather than magic. That framing matters. When I started, I let an agent draft entire client deliverables and shipped them with light edits. Two projects came back with corrections that cost me roughly four hours of unpaid revision time. After that, I rebuilt my process so the agents do the scaffolding and I do the judgment.

Here's the current setup, what actually earns money, and where it still breaks.

## The stack I actually use

I keep it deliberately small. Three agents, each with one job:

- A coding agent (I use Cursor with Claude 3.5 Sonnet) for boilerplate, refactors, and test generation.
- A research agent (Perplexity Pro) for competitor teardowns, API docs, and market sizing.
- A writing agent (Claude via API, temperature 0.3) for first drafts of proposals, status updates, and documentation.

I don't use an "autonomous" agent that books meetings or sends emails on my behalf. In my experience those create more cleanup than they save, because they can't read tone the way a client relationship requires.

## The workflow that changed my margins

The biggest shift was moving agents to the middle of the pipeline instead of the start or end.

Old flow: client brief → I write spec → I build → I write docs → I invoice.

New flow:

1. Client brief → research agent produces a structured competitive landscape and a list of open questions (15 minutes of my review).
2. I write a one-page scope with explicit acceptance criteria. This is the part agents are bad at; clients pay for the judgment.
3. Coding agent generates the scaffold, tests, and CI config. I review every diff. On a typical CRUD-heavy project this cuts build time from about 30 hours to 11.
4. I record a 5-minute Loom walking through the code. Clients rarely read docs, but they watch the video, and it reduces "how does this work" follow-ups by maybe 60%.
5. Writing agent drafts the handoff doc from my code comments. I spend 20 minutes fixing tone and specifics.

My effective hourly rate moved from roughly $75 to about $140 on fixed-price web projects, not because I charge more per hour but because I complete more projects per month.

## What I still do by hand

Anything that carries liability or relationship weight.

- Pricing and scope negotiations. Agents optimize for the literal question; clients often want a different framing.
- Security review of anything touching auth, payments, or PII.
- Final copy on landing pages. The agent's prose is competent and invisible, which is exactly the problem.
- Saying no. Clients pay freelancers to push back, and an agent will cheerfully agree to scope creep.

## The one honest limitation

Agent quality degrades sharply on codebases with inconsistent conventions. In a greenfield Next.js project, my coding agent is genuinely useful. Dropped into a five-year-old Rails app with three generations of patterns and a half-finished migration, it confidently produces code that compiles but violates local style, and I spend longer reviewing than writing. I've learned to quote "legacy codebase" projects at a higher rate and to lead with a paid audit week before committing to a build. That audit is also where I decide whether the agent helps or hinders.

## Pricing and client communication

I'm transparent with clients that I use AI tooling, but I don't lead with it. My line: "I use modern development tooling including AI assistants, the same way I'd use a framework or linter. You're paying for my judgment and the outcome." No one has objected. Two clients have asked for a discount "since AI does the work," and I declined with a breakdown showing hours saved versus hours of review and liability I still carry. Both stayed.

The discount request is actually a useful filter. Clients who want a discount because AI is involved usually also want fixed-price everything, unlimited revisions, and same-day turnaround. I pass on those.

## Concrete numbers from last quarter

- Average project size: $4,200
- Projects completed: 6 (versus 3-4 before agents)
- Time spent per project: ~18 hours (versus 32-40)
- Unpaid revision time: under 1 hour per project (versus 4-6)
- Tooling cost: about $95/month for Cursor, Perplexity, Claude API, and a transcription tool

The math is roughly $95/month against an extra $6,000-8,000/month in capacity. Even if those numbers halve, the tools pay for themselves.

## What I'd tell someone starting

Pick one agent and one repeated task. Automate that fully, including the review step. Measure whether your output quality holds. Only then add a second. The freelancers I know who got burned tried to automate the whole pipeline in a weekend, shipped mediocre work, and lost a referral relationship worth more than a year of tool subscriptions.

The agents are good at the boring middle. The edges, the parts clients remember, are still the job.
