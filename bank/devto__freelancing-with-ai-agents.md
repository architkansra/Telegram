# Freelancing with AI agents

# How I Run a Solo Freelance Business With AI Agents (And the One Thing That Still Eats My Time)

I started treating AI agents as junior contractors about eighteen months ago. Not chatbots I paste prompts into. Agents that run in a loop: take a task, call tools, write files, check their own work, hand back a result. That shift changed my freelance economics more than any single skill I have ever learned.

Let me be specific about what that means, because "AI agent" has become a meaningless phrase.

## What I Actually Mean by an Agent

A chatbot answers. An agent acts. In my setup, an agent has three things a chatbot lacks: a toolset (file system, browser, terminal, API calls), a planning step, and a feedback loop where it can notice its own errors and retry.

I run most of this through Claude Code for code tasks, Cursor with background agents for repo-level work, and a small custom LangGraph pipeline for content and research tasks. The custom one is roughly 400 lines of Python. It is not fancy. It has a researcher node, a drafter node, and a reviewer node. The reviewer can reject the draft back to the drafter with notes. That loop is the whole point.

## The Economics, With Real Numbers

Before agents, my effective hourly rate on a typical web project was around $45/hour. I was billing $1,200 for a small marketing site and spending 25-30 hours on it. Most of that time was not thinking. It was boilerplate, wiring, debugging CSS, writing placeholder copy, setting up deployments.

After agents, the same project takes 8-10 hours of my time. I still bill $1,200-$1,800 depending on scope. The math is obvious. My effective rate moved from ~$45 to ~$150/hour without raising my headline prices.

I did not raise prices because I was afraid of losing clients. That was a mistake I corrected later. If you are reading this and hesitating: raise your prices. Clients who pay for outcomes do not care how many hours you spent.

## My Weekly Workflow

I keep a single Kanban board with three columns: Inbox, Agent, Me. Every incoming task gets triaged within 24 hours. "Agent" means the agent can take it end to end with me reviewing only the final output. "Me" means it needs human judgment, taste, or a client conversation.

Roughly 60% of tasks land in Agent. 30% in Me. 10% get declined or parked.

For a code task in the Agent column, my process is:

1. Write a spec in a markdown file. Not a prompt. A spec with acceptance criteria, edge cases, and "do not touch" files.
2. Hand it to the agent with a starting command like "read SPEC.md, implement in a feature branch, run tests, open a PR, stop."
3. Review the PR diff myself. This is where I earn my money. I check for security issues, unnecessary complexity, and places where the agent invented APIs that do not exist.
4. Merge, deploy, notify client.

Step 3 is non-negotiable. I have seen agents hallucinate dependencies, write tests that assert nothing, and silently drop error handling. Trust but verify is not a slogan here. It is the job.

## The Content Side

For content work, my LangGraph pipeline handles research and first drafts. A typical deliverable is a 1,500-word article with sources. The agent researches, drafts, and a reviewer node checks claims against the sources. I then spend 30-45 minutes editing for voice and accuracy.

I sell these at $400-$800 each. Time invested: about an hour. That is the best margin in my business.

## What I Tell Clients

I am honest. My contract says I use AI tools to accelerate delivery and that a human reviews all output. No client has ever objected. Two have asked for discounts because "AI does the work." I declined both and they hired me anyway. Clients are not stupid. They know the alternative is a slower, more expensive freelancer. They want the outcome.

I do not put "AI-powered" in my marketing. It sounds gimmicky and attracts the wrong buyers. I market speed and reliability. The AI is how I deliver that.

## The Honest Limitation

Here is the trade-off I promised: agents are bad at ambiguity, and clients are full of ambiguity.

The single biggest time sink in my business is not writing code or content. It is translating a vague client request like "make it feel more premium" into a spec an agent can execute. That translation is pure human work. It requires taste, negotiation, and reading between the lines. No agent does it well. Probably no agent will do it well soon, because the problem is not language understanding. It is that the client does not know what they want until they see something.

So my real moat is not the agents. It is the ability to take a fuzzy human desire and turn it into a precise brief. The agents amplify that skill. They do not replace it.

If you take one thing from this article: learn to write specs. Everything else is tooling.

## Getting Started If You Are New

Do not build a framework. Pick one agent tool, Cursor or Claude Code, and run it on a task you have already done manually. Compare. Note where it hallucinated. Write down the correction. That correction becomes a line in your next spec. Repeat weekly.

Within a month you will have a personal playbook of failure modes. That playbook is worth more than any course.

I am not selling anything here. I am a freelancer who found a leverage point and wanted to write it down while it was still fresh. If you try this and it breaks something, email me. I have made most of the mistakes already.
