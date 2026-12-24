# Freelancing with AI agents

# How I Run a Freelance Practice With AI Agents (Without Losing the Human Part)

I treat AI agents as junior collaborators, not replacements. That distinction is the entire job.

The clients who hire me are not paying for keystrokes. They pay for judgment, taste, and someone who picks up the phone when production breaks. Agents make me faster at the mechanical parts, but the accountability stays with me. Here is what that actually looks like day to day.

## What I delegate

I hand off work that is well-specified and easy to verify:

- First drafts of copy, emails, and documentation
- Component scaffolding in React, Vue, or plain HTML/CSS
- Boilerplate API routes and CRUD handlers
- Unit and integration test drafts
- Research summaries across docs and changelogs
- Data transforms and one-off scripts

I keep by hand:

- Architecture and data modeling decisions
- Anything touching auth, payments, or migrations
- Client communication and scope negotiation
- Final review, QA, and deployment

The rule I use: if I cannot verify the output in under two minutes, I either do not delegate it or I break it into smaller pieces.

## The tools

I use three layers, and each has a job.

1. **An IDE assistant** (Cursor or GitHub Copilot) for inline completions while I type. Fast, low-friction, easy to reject.
2. **A terminal-based coding agent** (Claude Code or similar) for multi-file edits, refactors, and running commands. This is where most of the speed comes from.
3. **A general-purpose chat model** for brief intake, spec writing, and rubber-ducking.

I do not chase every new tool. I switch only when a tool demonstrably removes a step I currently do by hand. Churn in tooling is its own cost.

## A concrete workflow

A recent client wanted a marketing site with a contact form, CMS integration, and a small admin view.

1. **Intake.** I paste the client brief into a chat model and ask for a spec: routes, data shapes, edge cases, open questions. I get a draft in minutes.
2. **Spec review.** I read it, cut two features that were scope creep, add three questions for the client. This is the real work.
3. **Scaffolding.** The terminal agent generates the project skeleton, component stubs, and Tailwind config. I read every file before committing.
4. **Implementation.** I wire the CMS client, the form handler, and the admin view by hand. The agent writes the unit tests; I review and add edge cases it missed (empty states, malformed input, rate limits).
5. **Review.** Lint, typecheck, test run, manual click-through. Then deploy.

Boilerplate dropped from roughly a day to a couple of hours. The thinking parts did not shrink at all, and that is the point.

## Pricing

I do not charge less because I use agents. I charge the same, deliver more depth, or turn around faster. Clients are paying for the outcome and the accountability, not the hours.

For well-defined work I quote fixed price. For exploration I bill hourly with a cap and a written scope. I never bill agent time as if it were my time; the savings are mine to keep or reinvest.

## The honest limitation

Agents hallucinate. They invent package APIs, reference functions that do not exist, and confidently use deprecated options. They also miss context that lives in private repos, Slack threads, or a client's head.

The concrete cost: I spend real time verifying imports, running tests, and cross-checking docs. On a recent integration I lost an hour chasing a method an agent swore existed. It did not.

Two other trade-offs I have made peace with:

- **Skill erosion is real.** If I let agents write all the
