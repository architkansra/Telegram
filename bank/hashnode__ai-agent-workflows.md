# AI agent workflows

# Building AI Agent Workflows That Actually Finish the Job

I spent four months running a single AI agent workflow that was supposed to triage support tickets, draft replies, and route edge cases to a human. It worked beautifully in demos. In production it stalled on the third step for 11% of tickets and nobody noticed for three weeks. That gap between "looks great in a notebook" and "finishes the job in production" is the entire subject of this post.

## What I Mean by "Agent Workflow"

An agent workflow is not a chatbot. A chatbot answers a question and stops. An agent workflow takes a goal, breaks it into steps, calls tools, checks intermediate results, and decides what to do next until the goal is done or it hands off. The difference matters because chatbots are stateless and agent workflows are stateful, and stateful systems fail in stateful ways.

The workflow I run now has five stages: intake, classify, retrieve context, draft, verify. Each stage writes its output to a shared state object. The next stage reads from that state. If any stage fails, the whole run pauses and waits for a human review queue instead of silently producing garbage.

## The Example: Support Ticket Triage

Here is the concrete workflow, because abstractions without numbers are useless.

- Intake parses the ticket into structured fields: customer tier, product area, sentiment score, requested action.
- Classify maps it to one of 14 categories using a small model (I use a fine-tuned 7B parameter model for this, not a frontier model, because it is 8x cheaper and the accuracy gap is 3%).
- Retrieve context pulls the last 5 relevant knowledge base articles and the customer's account history.
- Draft writes a reply using a larger model with the retrieved context injected.
- Verify checks the draft against a checklist: correct product name, no hallucinated features, tone matches tier, includes next step. If it fails, it loops back to Draft once. If it fails again, it escalates.

The verify stage is the piece I added last and it cut my escalation review time from 40 minutes per day to 6. That single addition is worth more than every model upgrade I have ever done.

## Three Design Principles I Learned the Hard Way

**1. Separate the planner from the executor.** Early versions had one model decide the plan AND call tools. It would confidently call a tool with wrong arguments and then rationalize the result. Splitting into a planner that outputs a structured plan (JSON with allowed tools enumerated) and an executor that validates each call against a schema cut tool errors by roughly 70%.

**2. Make failure loud, not silent.** My first workflow logged errors to a file nobody read. Now every failed stage writes a row to a queue table with the ticket ID, stage name, and the model's reasoning. A human reviews the queue twice a day. Silence is the enemy.

**3. Cap the loop.** Agent loops that can retry indefinitely will retry indefinitely on ambiguous inputs. I cap each stage at 2 retries and the whole workflow at 5 total model calls. After that it escalates. This single rule prevented a runaway loop that once generated 340 draft attempts on one ticket before I killed it manually.

## Tools I Actually Use

- Orchestration: a plain Python state machine with explicit transitions. I tried two framework options and found them both added debugging time I did not have. The state machine is 200 lines of code I fully understand.
- Models: small classifier (7B, self-hosted) + large drafter (frontier API). Routing by task, not by default.
- Storage: Postgres for state, Redis for short-lived locks.
- Observability: every run logs stage timings, token counts, and retry counts to a metrics table. I review p95 latency weekly.

## The Honest Limitation

Here is the trade-off nobody puts in the headline: agent workflows are only as good as the verifier. If your verify stage is weak, you have built a very expensive way to produce wrong answers confidently. My verify stage is a checklist of 9 rules, and it misses things a human catches. Specifically, it does not catch tone mismatches that are subtle, and it cannot tell when a customer is angry in a way that requires a human even if the draft is technically correct. I accept this. The workflow handles 83% of tickets end to end, and the remaining 17% go to humans. That number has not improved in two months despite three prompt iterations on the verify stage.

## Where I Would Start If I Were Doing This Again

Start with the verify stage, not the draft stage. Write down the 5-10 rules a good human reviewer applies. Turn those into checks. Then build the draft stage to satisfy them. Then add classification and retrieval. The workflow will be worse at the start and you will know exactly why, because you defined "good" before "fast."

If you build in the opposite order, you will ship something that looks impressive and quietly fails on edge cases for weeks. I know because I did exactly that.
