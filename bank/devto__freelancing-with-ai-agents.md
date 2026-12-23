# Freelancing with AI agents

# How I Use AI Agents to Run a Freelance Business (Without Losing the Human Touch)

I charge $85/hour for full-stack freelance work, and about 60% of my billable hours now involve an AI agent somewhere in the loop. That number surprised me when I first calculated it, because I still feel like I'm the one doing the work. The agents aren't replacing my judgment; they're absorbing the parts of the job I used to do on autopilot.

Here is the actual setup, what I delegate, what I never delegate, and the one trade-off that almost made me stop.

## The stack I actually use

I keep this deliberately boring and cheap.

- **Claude** for writing, refactoring, and long-context reasoning. I pay for the pro tier and it earns its keep on any task over 200 lines of code.
- **Cursor** as my editor, with the agent mode on for boilerplate and tests.
- **n8n** (self-hosted) for glue: a webhook fires, an agent classifies the message, a draft reply lands in my inbox, I hit send or rewrite.
- **A local SQLite database** logging every agent run, token cost, and whether I shipped the output unchanged. This is the only reason I know the 60% number.

Total tooling cost: roughly $45/month. Everything else is prompt engineering and discipline.

## What I delegate without thinking

**First-pass code.** I describe the feature in a paragraph, paste the relevant files, and ask for an implementation plus tests. I read every line. I almost never accept the first output unchanged, but the scaffold saves me 40 minutes on a typical three-hour task.

**Client communication drafts.** Status updates, scope-change emails, polite "this is out of scope" messages. The agent gets the tone right about 80% of the time. I edit for specifics and send.

**Research and comparison.** "Compare these three auth libraries against these five criteria, with citations to their docs." I verify the citations. The agent is wrong about details often enough that I treat its output as a starting point, not an answer.

**Test generation.** Given a function, produce edge cases. This is the single highest-ROI use. It catches bugs I would have missed and takes two minutes.

## What I never delegate

**Architecture decisions.** An agent will happily propose a microservice split for a CRUD app. The cost of a bad architecture is months of pain, and the agent has no stake in that pain.

**Pricing and scope.** I tried letting an agent draft a proposal once. It underpriced by 30% because it optimized for "reasonable" rather than "what this specific client will pay." Pricing is judgment plus market knowledge, neither of which I can prompt in.

**Anything security-sensitive.** Auth flows, payment handling, anything touching user data. I write these by hand and review them twice.

**Final client-facing copy.** Landing page copy, case studies, anything with my name on it. Agents produce competent, generic prose. Competent and generic is how you become invisible.

## The workflow that actually works

1. I write a one-paragraph spec before touching any tool. If I can't write it, the task isn't ready for an agent.
2. I run the agent on a scoped subtask, not the whole feature.
3. I review the diff like I'm reviewing a junior developer's PR. I'm looking for subtle wrongness, not syntax errors.
4. I log the run: prompt, output, what I changed, time saved, cost.
5. Monthly, I read the log and adjust. Tasks where I changed more than half the output stop getting delegated.

That last step is the one most freelancers skip. Without it you have no idea whether your agents are helping or just moving work around.

## The honest limitation

Here is the trade-off I almost quit over: **agents make me faster at producing code and slower at understanding it.**

When I write a function by hand, I hold the whole model in my head. When I accept an agent's version, I understand the surface and miss the seams. Twice in one quarter I shipped code that passed tests and broke in production because I didn't deeply understand a code path the agent had generated. Both times the fix took longer than writing it myself would have.

My compromise: for any code I expect to maintain for more than three months, I rewrite the agent's output in my own style after it works. Slower upfront. Cheaper later. I treat the agent's version as a prototype I am allowed to throw away, not as the deliverable.

## If you are starting out

Pick one task you do every week that is genuinely tedious and well-defined. Automate that one thing for a month before adding anything else. Measure whether you actually saved time, not whether it felt faster. Most people skip the measurement and end up with a pile of half-working automations and a higher token bill.

The agents are real leverage. They are also very good at making you feel productive while quietly eroding the deep understanding that makes you valuable. Keeping both of those facts in view is the whole job.
