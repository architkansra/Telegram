# Freelancing with AI agents

# How I Use AI Agents to Run a One-Person Freelance Business

I bill about $6,400 a month as a solo freelancer. I do not have a VA, an editor, or a junior developer. What I have is a small stack of AI agents wired into my workflow, and a very clear rule about what I will and will not let them touch.

This is not a post about replacing yourself. It is about buying back the hours you currently spend on work that nobody pays you for.

## What I Actually Mean by "Agent"

A chatbot answers a question. An agent takes a task with a goal, uses tools, and loops until the goal is met or it gets stuck.

In practice that means: I give it a brief and a set of allowed actions (read files, run tests, call a search API, write to a drafts folder), and it works until the success condition is satisfied. If it cannot satisfy it, it stops and asks. That last part is the whole game.

## The Three Agents I Run

**1. Intake agent (lead qualification).** New inquiries land in a Gmail label. The agent reads the thread, checks the sender's domain against my past clients, pulls a rough budget signal from the message, and drafts a reply in my voice with three things: a clarifying question, a price range, and a link to my intake form. I review every draft before it sends. It takes me about 90 seconds instead of 12 minutes.

**2. Delivery agent (code tasks).** For a scoped ticket — "add Stripe webhook handler for invoice.paid, write tests, open PR" — I hand the agent the repo, the ticket, and the test command. It branches, implements, runs the suite, and opens a draft PR with a summary. I review the diff. Average ticket: 4 hours of my old time, now 45 minutes of review.

**3. Reporting agent (weekly status).** Every Friday it pulls merged PRs, closed tickets, and time-logged entries, and writes a status update per active client in their preferred format. I skim and send. This used to eat a full hour; now it is five minutes.

## The Setup That Made It Work

Three things mattered more than the model choice:

- **Scoped permissions.** Each agent gets exactly the tools it needs and nothing else. The intake agent cannot touch my repo. The delivery agent cannot send email. This is boring and unglamorous and it is the only reason I sleep.
- **Written success criteria.** "Done" must be checkable. "Tests pass and PR opened" is checkable. "Make it good" is not. When I skipped this, agents would confidently declare victory on half-finished work.
- **A human gate on money and clients.** Anything that touches a contract, an invoice, or a client relationship stops for my approval. No exceptions. I lost one afternoon early on when an agent drafted a reply that quietly discounted a retainer; that rule exists because of that afternoon.

## Numbers

- Time on intake: 12 min → 1.5 min per lead
- Time on a scoped ticket: ~4 hr → ~45 min review
- Time on weekly reporting: ~60 min → ~5 min
- Model + tooling cost: roughly $140/month across all three agents
- Net effect: I took on two extra retainers without adding hours to my week

## The Limitation I Will Not Pretend Away

Agents are excellent at executing a spec and terrible at knowing when the spec is wrong. Every serious bug I have shipped in the last year traced back to a task where the brief was ambiguous and I let the agent fill in the gap. The fix is not a better prompt. The fix is that I now write a one-paragraph "definition of done" before I hand anything over, and if I cannot write that paragraph, the task is not ready to be delegated.

## If You Are Starting

Pick one repeating task that has a checkable outcome and a clear input. Wire up an agent with the minimum tools needed. Review its output for two weeks before you let it run unattended. Then add the next task. Do not try to automate your whole business in a weekend — I did, and I spent a week undoing it.

The leverage is real. The guardrails are the product.
