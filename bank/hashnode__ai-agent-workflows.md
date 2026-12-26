# AI agent workflows

# Running AI Agent Workflows Without Babysitting Them

I built my first autonomous agent workflow because I was tired of copying data between three tools by hand. It started as a script that read a spreadsheet, asked a model to summarize each row, and wrote the results back. That worked for fifty rows. It broke at five hundred because the model hit rate limits, one row had malformed JSON, and no one was watching the logs.

What follows is how I structure agent workflows so they can run unattended, fail safely, and stay cheap enough to justify.

## The pattern I use

I think of an agent workflow as a directed graph, not a chat. Each node does one thing: fetch, transform, decide, or act. Edges carry state. I keep the graph small—usually four to six nodes—because every extra hop multiplies the chance of a silent failure.

I also separate planning from execution. One agent decides what needs to happen; different, narrower agents carry out the steps. A general-purpose model is too expensive and too unpredictable to be inside every node.

## A concrete workflow: processing inbound support messages

Here is a workflow I run to triage incoming messages. It is linear with one branch and one safety gate.

1. **Ingest.** A poller checks an inbox every ten minutes and pulls messages older than five minutes. This delay prevents racing with messages still being composed by the sender.
2. **Classify.** A classifier reads the subject and body and outputs one label: billing, technical, or spam. I force JSON output and set temperature to zero. One LLM call per message.
3. **Route.** Billing messages go to a refund-checker that queries a payment database. Technical messages go to a docs-search node that pulls three relevant articles from a vector index. Spam goes straight to archive.
4. **Draft.** A writer agent composes a reply using the retrieved context. It must cite at least one source for technical replies, or it fails validation.
5. **Gate.** If the classifier’s confidence score is below 0.85, or if the draft contains a refusal phrase, the message queues for human review. Otherwise, it sends automatically.

## Tools and numbers I actually set

- **Language:** Python. The workflow logic is plain functions; the agents are thin wrappers around an LLM API.
- **State store:** Redis. Each run gets a UUID key with a 24-hour TTL. If a node crashes, the next run can resume from the last completed step instead of starting over.
- **Queue:** A simple FIFO queue with a visibility timeout of 120 seconds. If a worker does not acknowledge a message within that window, the message reappears for another worker.
- **Retries:** Maximum three retries per node, with exponential backoff starting at two seconds. After three failures, the item moves to a dead-letter queue for manual inspection.
- **Timeouts:** Each LLM call has a hard 30-second timeout. The full workflow must finish within ten minutes or it is aborted.
- **Cost guardrail:** I set a daily dollar cap per workflow. Once hit, new instances pause until the next day.

## Error handling is the product

Most of my time goes into handling what happens when things go wrong, not into the happy path.

- **Malformed JSON:** The classifier wrapper retries with a stricter system prompt on the second attempt. On the third, it falls back to a keyword-based rule engine.
- **Empty results:** If docs-search returns nothing, the draft writer is instructed to say “I could not find relevant documentation” instead of hallucinating an answer.
- **Partial sends:** The email sender is idempotent. It checks whether a message ID has already been delivered before sending, so a retry never duplicates a reply.

I log every transition
