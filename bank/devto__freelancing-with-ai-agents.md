# Freelancing with AI agents

# How I Actually Use AI Agents in My Freelance Work (And What I Still Do Myself)

I have been freelancing for six years, mostly writing technical content and building small automation scripts for clients. About eighteen months ago I started folding AI agents into my delivery process, not because I wanted to "leverage AI" (please never use that phrase in a proposal), but because I was turning down work I wanted to take.

Here is the honest version of what changed, what did not, and the one billable mistake I still make.

## The problem I was actually solving

I was good at two things: scoping a client's messy problem into a clear deliverable, and writing the final artifact. Everything between those two steps ate my time. Research loops, first drafts of boilerplate code, tabulating requirements documents, chasing down the third reference that contradicts the second.

I am not slow. I just have finite hours and a finite tolerance for copy-pasting from documentation tabs.

## What an "agent" means in my practice

I keep the definition narrow. An agent, for me, is a tool that can take a goal, take actions (read files, run code, search the web, call APIs), and loop until it reaches that goal or hits a stop condition. Not a chatbot. Not autocomplete. Something that does work and reports back.

The ones I use regularly:

- **Cursor** with Composer agent mode for code-heavy projects. I give it a repo and a task like "add pagination to the /users endpoint following the pattern in /posts." It reads the surrounding code, makes the change, runs the tests. I review the diff.
- **Claude Code** in the terminal for repo-wide refactors and anything touching a database schema. The diff review is where I earn my money; the mechanical edits are not.
- **A custom research agent** I built on top of an LLM with web search and a scratchpad file. It takes a question like "what are the three common failure modes of X library in production, with citations," and returns a structured markdown doc with sources. I verify every citation myself before it goes to a client.

I deliberately do not use agents for the scoping conversation, the client relationship, or the final voice of any piece of writing. Those are the parts clients are actually paying me for, and they are also the parts agents are worst at.

## A concrete project, with numbers

A recent job: a client needed a migration guide for moving from Library A to Library B, roughly 4,000 words, plus three working code examples. Typical quote: 18 hours. Typical actual: 22, because the code examples always balloon.

With agents:

- Research phase: I pointed my research agent at "migration differences, breaking changes, and community-reported pitfalls between A and B." It returned a 1,200-word brief with 14 citations in about 9 minutes. I spent 45 minutes verifying citations and adding two it missed. Net research time: ~55 minutes vs. my usual 3 hours.
- Code examples: Cursor built the three examples in roughly 20 minutes of agent time. I spent 1 hour 20 minutes reviewing, fixing an off-by-one error it introduced in example two, and writing the explanation comments that make them teachable. Normally this is 4 hours.
- Writing the guide: I wrote it myself. 5 hours. An agent could have drafted it, but the voice and the "here is the mistake everyone makes" framing is what the client hired me for.
- Total: ~7.5 hours. Billed at the original quote of 18 hours at my rate.

I did not discount the invoice. I delivered in fewer calendar days, the work was better than my solo baseline, and the client got a faster turnaround. That is the value exchange. I am not going to penalize myself for being efficient, and clients who would ask me to are not clients I want.

## How I price this now

Three changes I made to my pricing after the first few agent-assisted projects:

1. **I stopped quoting hours for code-heavy work.** I quote fixed prices per deliverable. Hours-based billing punishes efficiency, and clients cannot tell whether 6 hours of agent-assisted work is "really" 6 hours. Fixed price removes that conversation.
2. **I added a "review and verification" line to every proposal.** Something like: "All generated code and research is reviewed, tested, and verified by me before delivery." This sets the expectation that the output is mine, not the agent's, and it quietly justifies the rate.
3. **I raised rates on research-heavy deliverables by about 15%.** Not because they take longer now, but because I can take on more of them, and the market for "person who actually checks the citations" is thinner than people assume.

## The honest limitation

Here is the part I do not love admitting: **agents make me worse at estimating how long verification will take.**

The generation is fast. The review is not. And review scales non-linearly with complexity. A simple endpoint addition takes 5 minutes to verify. A schema migration with three interacting tables takes an hour, because I have to hold the whole system in my head and confirm the agent did not quietly change an invariant somewhere.

I have underquoted twice because I estimated generation time instead of verification time. Both times I ate the difference. My rule now: whatever the agent produces, I estimate review time by assuming it is 70% correct and needs 30% rework, and I price for that. It is conservative and it has saved me.

## What I still do entirely by hand

- Client scoping and kickoff calls. The whole point is to understand what they actually want vs. what they said.
- Anything touching production data or credentials. Agents do not get prod access. Ever. I have a hard rule here and I have not broken it.
- Final edits on anything with my name on it. The voice is the product.
- Pricing and negotiation. No agent is going to advocate for my rate better than I will.

## If you are starting

Pick one workflow, not your whole practice. The best candidate is the task you find most tedious and most mechanical, where the output is easy to verify. Research synthesis was mine. Yours might be test generation, documentation, or boilerplate scaffolding.

Build or adopt one agent for that one task. Run it on three real projects before you change your pricing. You will learn where it lies to you, which is more important than where it helps.

Then raise your
