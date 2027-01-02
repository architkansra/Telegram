# AI agents

# AI Agents: What Actually Works for Me

An AI agent is just a loop: it takes a goal, breaks it into steps, picks a tool for each step, runs it, checks the result, and decides what to do next. That's the whole trick. The "intelligence" is mostly in the planning, not the individual steps.

**A concrete example from my workflow**

I have an agent that handles inbound support emails. It reads each message, classifies intent (refund request, bug report, feature ask, spam), pulls the relevant account data from my CRM, drafts a reply in my voice, and queues it. It only interrupts me when confidence is low or the request involves money. Result: roughly 4 hours back per week, and response time dropped from "whenever I check" to under an hour.

**The three pieces that matter**

1. **Tools, not just chat.** An agent without tools is a very expensive autocomplete. Give it read/write access to the systems where the work actually happens.
2. **Guardrails.** Hard limits on what it can do without approval. Mine cannot send emails, issue refunds, or delete data. It proposes; I confirm.
3. **Memory.** Without context across runs, it re-asks the same questions. A simple log of past decisions (what I approved, what I rejected and why) cut my correction rate by about half.

**The honest limitation**

Agents are bad at ambiguity. Give one a vague goal like "make our onboarding better" and it will confidently produce a pile of plausible-sounding changes that don't hold up. They excel at well-defined, repeatable tasks with clear success criteria. Treat them like a fast, literal junior employee who needs explicit instructions and a review step — not a strategist.

If you're starting out, pick one boring, repetitive workflow you do weekly, define the inputs and outputs precisely, add a human approval gate, and run it for a month before expanding. That's where the real value is.
