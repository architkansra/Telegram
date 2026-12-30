# Freelancing with AI agents

# How I Use AI Agents to Deliver Freelance Projects (Without Billing Myself Out of a Job)

I've been freelancing for about six years now, and roughly the last eighteen months I've had AI agents doing chunks of the work that used to eat my weekends. Not a rebrand into "AI consultant" — I'm still the same developer who takes on backend API work, data pipelines, and the occasional front-end rescue. But my throughput roughly doubled, and my hourly rate went up instead of down. Here's the honest version of how that happened.

## What I Actually Mean by "Agent"

Most clients — and most freelancers — use "AI" to mean a chat box. You ask, it answers, you copy. That's fine, but it's not what changed my business.

An agent, in the sense I'm using, is a tool that can take a goal, break it into steps, run those steps against my actual codebase or environment, and report back. The ones I use daily: Claude Code in the terminal for navigating repos and writing patches, Cursor's agent mode for multi-file edits, and a small custom Python harness that chains a model call into a linter into a test runner. The distinguishing feature is the loop — the tool observes output, decides the next action, and repeats. That loop is what makes it worth real money.

## Where I Deploy Them First

I never hand an agent the whole project. I hand it the boring middle.

**Boilerplate and scaffolding.** A new client project usually means a repo with auth, logging, config, database migrations, CI. I describe the stack once, point the agent at an existing template repo, and let it scaffold. What used to be a day is now ninety minutes of review.

**Test writing.** This is the highest-ROI use I've found. I write the implementation, then I hand the agent the function and ask for edge-case tests. It produces twelve tests, I delete three that assert the wrong thing, I keep nine. Catching the wrong ones takes ten minutes. Writing them myself used to take an hour.

**Refactoring under a spec.** "Rename this service, update all callers, keep the API identical." Tedious for a human, mechanical for an agent. I review the diff, run the suite, ship.

**Log archaeology.** A client sends a 400-line stack trace. I paste it in, ask the agent to trace which of our services touched which line, and what changed in the last deploy. Saves me from grepping across four repos.

## What I Don't Use Them For

Client communication. I write my own emails. Clients can smell templated empathy, and the one time I let a model draft a "we need to extend the timeline" message, the client replied asking why I sounded different. Trust is the product in freelancing; I don't outsource it.

Architecture decisions with irreversible cost. Picking the database, the queue, the deployment shape. The agent will give you a confident answer. Confident is not the same as right, and "we picked Kafka and now we're stuck with it" is a conversation I'd rather have with my own judgment.

Anything involving client data I haven't been cleared to share. I keep a local model for the occasional case where I need to analyze a client's logs without sending them anywhere. It's slower and worse, but it's the only ethical option.

## The Billing Question

This is where freelancers get nervous, and they should. If your agent does in two hours what used to take twelve, do you bill two hours or twelve?

I bill by the project, not by the hour, and that's the move that made this work. My rate is based on outcome and risk, not keystrokes. A client pays $4,000 for a pipeline. I deliver it in a week instead of three. The client got a faster delivery. I got my time back. Nobody got exploited, because the contract was about the deliverable.

The one place I still bill hourly: incident response and on-call work, because the value there is availability, not output. For everything else, flat fee.

## The Honest Limitation

Here's the trade-off nobody mentions: agents make me faster at the work I'm good at, and they make me worse at the work I'm bad at.

When I'm deep in a familiar stack, the agent is a force multiplier. When I'm in an unfamiliar stack — say, a client's legacy Rails app I've never touched — the agent confidently produces code that looks right and isn't. It hallucinates APIs. It invents methods on libraries. And because it writes so fast, I ship the mistake faster than I would have typing it myself.

The failure mode isn't "the AI is wrong." The failure mode is "the AI is wrong and I trusted it because it was fast." My fix is boring: every line an agent writes in an unfamiliar codebase gets reviewed as if a junior wrote it, and I run the tests before I even read the diff. Slower, but the bugs don't reach the client.

## What This Means for Your Rates

The freelancers who'll lose money to AI are the ones selling hours of typing. The ones who'll make more are the ones selling judgment, relationships, and accountability. An agent can write the code. It can't sit in a client's sprint planning and push back on scope. It can't own the 2am outage. It can't tell a founder their architecture idea is wrong.

I raised my rates 30% last year and lost two clients. Both were the kind of client who wanted cheap hours, not outcomes. I replaced them within a month with clients who wanted the deliverable and didn't care how many keystrokes it took. That's the game now.

## A Starting Point If You Want to Try This

Pick one project type you do repeatedly. Write down the ten steps. Figure out which three are mechanical. Give those three to an agent for two weeks. Keep a log of what it got right and what it got wrong. Adjust. Don't touch pricing until you've done this for a month — you need data on your own speedup before you can price it.

And read every line before it ships. That part hasn't changed.
