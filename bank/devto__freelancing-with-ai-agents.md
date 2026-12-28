# Freelancing with AI agents

# How I Freelance with AI Agents (and What I Charge)

Most freelancers I talk to fall into one of two camps. Either they refuse to use coding agents at all, calling it cheating, or they let the agent drive and ship whatever it produces. I sit in the middle, and that middle is where the money is. The agent drafts. I own the architecture, the constraints, and the review. The client pays for an outcome, not for keystrokes.

Here is the workflow I actually bill around, the numbers I charge, and the one trade-off I have not been able to engineer away.

## The stack I bill around

I keep the toolset small so I can switch between projects without relearning anything.

- **Cursor** for interactive editing inside a familiar IDE. Good for small features, bug fixes, and anything where I want to see the diff as it happens.
- **Claude Code** for multi-file refactors, scaffolding a new service, or turning a written spec into a working skeleton across a repository.
- **Aider** for fast command-line patches when I am already in a terminal and do not want to leave it.

I do not mention "AI" in proposals. Clients are paying for a working product, a deadline, and someone accountable when it breaks. The tooling is my business, not theirs. If a client asks, I answer honestly, but I have never had a proposal rejected for using an agent, and I have never had one accepted because I advertised one.

## A typical engagement

A small web app that used to take me two solid weeks of solo work now takes four to five days. The shape of the work changed more than the amount of it.

1. **Scope and spec, by hand.** I write the spec myself. Routes, data model, edge cases, failure modes. This is the part the agent cannot do well, because it requires understanding what the client actually needs, which is usually not what they asked for.
2. **Scaffold with the agent.** I feed the spec to Claude Code and let it build the skeleton: project structure, routing, models, a first pass at the UI. I watch the diff, not the screen.
3. **Tests before features.** I have the agent write the test suite against the spec before it writes more implementation code. This single step catches more hallucinated APIs than anything else.
4. **Line-by-line review.** Every diff gets read. Not skimmed. Read.
5. **Deploy and hand over.** I handle deployment, environment variables, and the runbook. The agent never touches production credentials.

I charge flat project fees for this kind of work: typically between two thousand five hundred and six thousand dollars for a small app, depending on integrations and data complexity. Hourly billing and agents do not mix. If the agent makes me faster, hourly billing punishes me for being efficient. Flat fees reward the outcome and keep the incentive aligned.

## Where I refuse to use agents

Three categories stay manual, no exceptions.

- **Stateful data migrations.** Moving production data between schemas is irreversible work. An agent can write the migration script, but I write the rollback and run it against a copy of production myself.
- **Anything touching payments.** Stripe webhooks, PCI-adjacent flows, refund logic. The cost of one hallucinated edge case is a chargeback or worse.
-
