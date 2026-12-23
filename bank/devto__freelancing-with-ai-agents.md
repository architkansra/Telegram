# Freelancing with AI agents

# How I Use AI Agents to Deliver Freelance Projects in Half the Time

I started using AI agents in my freelance work about eighteen months ago, and the results have been concrete enough to share. Not "AI will revolutionize your workflow" — actual numbers from actual projects.

I build web applications and automation scripts for small businesses. Typical project: a custom dashboard, an API integration, or a data pipeline. Before agents, a standard dashboard project took me roughly 35-40 hours spread across two weeks. My last three comparable projects averaged 17 hours each. Same quality, same revisions, half the calendar time.

Here is exactly what changed.

## The Three Agents I Actually Use

I do not use one magic tool. I use three specialized agents, each scoped to a single phase of work.

**Agent one: scaffolding and boilerplate.** I use Claude Code for initial project scaffolding — file structure, routing, database schema, auth boilerplate. I give it a written spec in a markdown file and it produces a working skeleton. On my last Next.js dashboard, this saved me about six hours of setup and configuration. The output is never perfect. It sometimes chooses a folder structure I would not have chosen, and I always review and rename before committing. But it gets me from zero to running locally in twenty minutes instead of an afternoon.

**Agent two: test generation.** I use a separate agent session focused only on writing tests. I feed it a function signature and expected behavior in plain English, and it produces Jest or Vitest tests. This is where I see the biggest time savings because writing tests is the part of my job I find most tedious. A function that would have taken me twenty minutes to test properly takes about four minutes of review after the agent drafts it. I caught a subtle edge case last month — null input on a date parser — that I probably would have missed. The agent generated a test for it because I mentioned "handle missing values" in my prompt.

**Agent three: documentation.** I use an agent to draft README files, API docs, and inline comments. This is the lowest-risk application because documentation errors do not break production. I spend about ten minutes editing per document. Previously this took me forty-five minutes to an hour.

## The Workflow That Makes It Work

The mistake I made early on was treating agents like junior developers — giving vague instructions and hoping for good output. That produced garbage. What works is treating them like very fast typists who need explicit specifications.

My current process for a new project:

1. Write a one-page spec in markdown. Feature list, data model, user flows, API endpoints. Takes me about an hour.
2. Feed the spec to the scaffolding agent. Review and correct the output. Two hours.
3. Write the business logic myself. This is the part I enjoy and where my expertise actually matters. Four to six hours.
4. Run the test agent on each function. Review and adjust. Two hours.
5. Write docs with the doc agent. Edit. One hour.
6. Deploy and do final QA. Two hours.

That totals roughly twelve to fourteen hours for a project that previously took me thirty-five. The remaining hours went to things that required judgment — architecture decisions, edge case handling, client communication, and deployment troubleshooting.

## What I Charge

I did not lower my rates. My clients pay for outcomes, not hours. A dashboard that previously cost them $3,500 still costs $3,500. The difference is that I can now take on two projects in the time it used to take for one. My monthly revenue went from roughly $7,000 to $11,000 without adding weekend work.

I did lose one client because I was too fast and they felt the price was too high for the apparent effort. I replaced them within a week with a referral who did not care about hours.

## The Honest Limitation

Here is the trade-off nobody talks about: agent-generated code is harder to debug when something breaks in production. I spent four hours last month tracking down a race condition in an agent-generated database migration script. The code looked correct. It passed tests. But it mishandled concurrent writes under load. If I had written it myself, I would have caught the pattern because I have been burned by it before.

The fix is simple but adds overhead: I now review every line of agent-generated code that touches data persistence, concurrency, or authentication. I do not trust the agent for those categories. The time savings disappear for those specific modules, but the rest of the project still benefits.

## Getting Started

If you want to try this, start with documentation. It is the lowest-risk, highest-immediate-value application. Pick a project with a README you have been meaning to write. Draft it with an agent, edit it, publish it. You will see the time savings in one afternoon.

Then move to tests. Then scaffolding. Do not start with core business logic. That is where your expertise is irreplaceable and where agent mistakes are most expensive.

The agents are tools, not replacements. The freelancers who will struggle are the ones who let agents do the thinking. The ones who will thrive are the ones who use agents to eliminate the typing.
