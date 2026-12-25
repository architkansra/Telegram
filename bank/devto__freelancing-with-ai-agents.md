# Freelancing with AI agents

# How I Use AI Agents to Run a One-Person Freelance Business (And Where It Breaks Down)

Three years ago my freelance practice capped out at roughly 34 billable hours a week. Not because I lacked clients — I had a waitlist — but because everything around the actual work (proposals, status updates, invoice chasing, scope clarification, handoff docs) ate the other 16 hours. I wasn't working less; I was producing less.

I didn't fix this by hiring. I fixed it by handing the connective tissue of the business to AI agents and keeping the judgment calls for myself.

Here's the actual stack and workflow, including the part that still bites me.

## What I Mean by "Agent" (Not a Chatbot)

A chatbot answers a question. An agent takes a goal, breaks it into steps, calls tools, and reports back with a result. The distinction matters because most freelancers stop at the chatbot layer and wonder why nothing changed.

My agents are built on top of an LLM with tool access: file read/write, a browser, a calendar API, an email draft endpoint, and a project tracker (I use Linear; Notion or Trello works the same). Each agent has a narrow mandate and a written "job description" in a system prompt. I keep them narrow on purpose — a generalist agent hallucinates more and costs more tokens.

## The Five Agents I Actually Run

**1. Proposal Agent.** Input: a brief from a prospect (pasted email or call transcript). Output: a structured proposal with scope, timeline, price tiers, and three questions I should ask before signing. I review every proposal before sending; the agent drafts, I edit. Time saved: about 90 minutes per proposal. I send roughly six a month.

**2. Status Report Agent.** Runs Monday morning. Pulls task state from Linear, summarizes completed work, flags blockers, drafts the client email. I read it, fix one or two things, send. Saves 30–40 minutes per client per week. With five active clients that's ~3 hours.

**3. Scope Guard Agent.** Triggered when a client sends a message containing words like "also", "quick", "small", or "while you're at it". It doesn't reply to the client. It writes a one-paragraph internal memo: "this is likely out of scope, here's the delta, here's suggested pricing for the add-on." I decide. Catches scope creep I used to silently absorb.

**4. Invoice Chaser.** Day 7, 14, 21 past due. Drafts progressively firmer emails, each one referencing the original invoice number and deliverable. I've never had to send the third one, but it's there.

**5. Handoff Agent.** When a project closes, it compiles a markdown document: architecture decisions, credentials locations (not the credentials themselves), known limitations, maintenance notes. This is the document I used to skip and regret skipping.

## The Workflow Glue

The agents don't talk to each other directly. They share state through a single folder of markdown files in a Git repo — one file per client, one file per project. The agent reads the client file at the start of a task and appends to it at the end. This is boring and low-tech and it's why it works. A database would be more elegant and I'd spend a week maintaining it.

I trigger most agents manually from a small CLI wrapper I wrote in Python (about 120 lines). Two of them — Status Report and Invoice Chaser — run on cron. Total infrastructure cost: roughly $45/month in API calls at current usage, plus my time.

## The Numbers

Before agents: ~34 billable hours/week, ~16 hours/week on business ops, ~$8k/month revenue.

After six months of running this: ~38 billable hours/week, ~5 hours/week on ops, ~$11k/month revenue. The revenue gain came from capacity, not rate increases. I raised rates once during this period; that's a separate lever.

I want to be careful not to oversell this. The first two months were worse, not better. I was debugging prompts, rewriting tool schemas, and re-running agents that produced garbage. The break-even point was around week seven.

## Where It Breaks Down (The Honest Part)

**Agents are confident liars about state.** Twice, the Status Report agent told a client a feature was shipped when it was merged to staging but not production. The agent read "merged" and interpreted it as "done." I now require a human-readable `status:` field in Linear that only I set, and the agent is instructed to ignore any task whose status field is empty. This fixed it, but only because I caught it twice first.

**Clients can tell when something is templated.** The first version of the proposal agent produced proposals that all opened with "I'm excited to work with you." Two clients mentioned it. I now feed it three of my past proposals as style examples and explicitly ban certain phrases. The proposals are better but not indistinguishable from my own writing, and I've accepted that.

**The Scope Guard agent produces false positives.** About one in four flagged messages were actually in scope. I tuned the trigger words down, but the agent still flags roughly 30% of messages that don't need flagging. I accept this because the cost of a false positive (30 seconds to dismiss) is lower than the cost of a missed scope creep (hours of unpaid work).

**Context window limits hit around project month four.** A single client file grows past what fits comfortably in context. I now maintain a "client summary" file that the agent updates weekly, and the agent reads the summary plus only the last 30 days of the detailed file. This is a hack. It works.

## What I'd Do Differently

I'd start with one agent, not five. The proposal agent alone paid for the learning curve. Adding the others before the first one was solid just multiplied the debugging.

I'd also write the "job descriptions" before writing any code. Half my wasted time was rewriting prompts because I hadn't decided what the agent should *not* do.

## The Line I Won't Cross

I don't let agents send anything to a client without me reading it first. Not because I think they'll embarrass me — they already have, mildly — but because the client relationship is the asset. The agent is the assembly line. I'm the quality control. If I automate quality control too, I'm not freelancing anymore; I'm running a content farm with my name on it.

That's the trade-off I've accepted: I get my evenings back, but I stay in the loop on every client-facing word. For me that's the right deal. For you it might not be — but I'd argue you should figure out which side of that line you're on before you
