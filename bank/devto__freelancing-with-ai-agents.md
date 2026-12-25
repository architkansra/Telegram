# Freelancing with AI agents

# How I Built a Freelance Workflow Around AI Agents (and What Broke)

I've been freelancing in software for about six years, and for the last eighteen months I've been running my projects through a small stack of AI agents. Not as a gimmick — as actual infrastructure. This post is about the specific setup, the numbers, and the one place where it fell apart on me.

## What "AI agent" actually means in my workflow

I'm not talking about chatbots. An agent, in my usage, is a tool that can take an action across multiple steps without me prompting each one. The difference matters: a chatbot answers a question; an agent completes a task.

My stack has four pieces:

- **Claude Code** for repo work — refactors, migrations, writing tests
- **Cursor** for in-editor generation and inline edits
- **A custom agent (LangGraph + OpenAI)** that triages client emails and drafts replies
- **n8n** for glue — moving things between the above

Total monthly cost: roughly $80 in API fees plus $20 for Cursor Pro. That's it.

## The project that made me take agents seriously

A client needed a Rails app migrated from 6.1 to 7.1. Normally that's a three-to-four-week engagement for me. I scoped it at 80 hours.

I used Claude Code to do the mechanical work: updating `config.load_defaults`, fixing deprecated calls, running the test suite after each change. I reviewed every diff. I did not let it merge anything without my eyes on it.

Total time: 22 hours. I billed the scoped 80 and the client was happy because it shipped early. That gap — 58 hours of my life back — is when I stopped treating agents as toys.

## Where agents earn their keep now

Three areas, in order of reliability:

**1. Test writing.** I point an agent at a module and say "write tests for the happy path and the three edge cases in comments." It gets about 70% right. I spend 15 minutes fixing the rest. Net: tests I would have skipped get written.

**2. Dependency updates.** Renovate or Dependabot opens the PR; the agent reads the changelog and writes a migration summary. I approve or push back. Saves maybe 2 hours per month across clients.

**3. Email triage.** The LangGraph agent reads incoming client messages, classifies them (bug report, feature request, billing question), and drafts a reply in my voice. I edit and send. This one saves the most *stress*, not necessarily time — I used to dread inbox days.

## Where I draw the line

I do not let agents:

- Touch production databases
- Send emails without my review
- Make architectural decisions
- Talk to clients directly

Every one of those is a line I drew after something went wrong. The email one in particular — I had a draft that confidently told a client a feature would ship "next sprint" when it was actually three sprints out. The agent had hallucinated a timeline from a casual mention in a standup note. I caught it in review, but only because I was reading carefully. That's the lesson: agents are confident, and confidence is not accuracy.

## The honest limitation

Here's the trade-off nobody puts in the marketing: **agents multiply your throughput but they also multiply your review burden.**

Before agents, I wrote code slowly and reviewed nothing. Now I review everything an agent produces, and review is its own skill. I spend roughly 40% of my "saved" time reviewing agent output. The net gain is still positive — I'd estimate 30-40% more billable capacity — but it's not the 5x that people imply. If you're not willing to be a careful reviewer, agents will quietly ship bugs into your clients' codebases and you'll find out at 2am.

## Pricing advice

Don't discount your rates because you used an agent. The client is paying for the outcome and the accountability, not the keystrokes. I charge the same hourly rate I charged before. The difference is I can take on more clients at that rate, or finish fixed-price projects faster.

The one exception: if an agent genuinely does 90% of a task and I'm just glancing at it, I'll sometimes quote a fixed price that assumes partial automation. I don't advertise that. The client gets a fair price; I get margin.

## If you're starting from zero

Week one: pick one tool. I'd start with Claude Code or Cursor, whichever fits your editor. Use it on a low-stakes task — writing tests for an existing module, or a refactor you've been putting off. Review every diff. Get comfortable with the failure modes.

Week two: add a second tool only if the first one has stuck. Most people never need more than two.

Week three: measure. Track hours before and after on a comparable task. If the number isn't moving, the agent isn't helping — usually because the review time is eating the gains.

That's the whole playbook. No magic, no thousand-dollar course. Just a careful human in the loop.
