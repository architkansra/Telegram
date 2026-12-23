# AI workflows

# How I Build AI Workflows That Save Time Without Creating New Work

I used to answer the same customer questions six or seven times in a row, then rewrite the same follow-up email with slightly different wording. The work felt small in the moment, but it consumed the best part of my morning. The fix was not a bigger AI prompt. It was a workflow that decided when AI should speak, what it should read, and what a human still had to approve.

This is the system I use for repetitive knowledge work: client emails, meeting notes, content drafts, and simple research summaries. It is deliberately boring. Boring workflows are the ones that survive.

## The Problem I Was Actually Solving

Most AI experiments fail because they start with generation. Someone opens a chat window, types a vague request, gets a passable answer, and calls it productivity. Then the real work begins: checking facts, fixing tone, copying the result into another app, and remembering what happened.

I was not saving time. I was moving friction around.

So I stopped asking, “What can AI write?” and started asking, “Which step in this process is deterministic, repeatable, and low-risk enough to automate?”

That question changed everything. AI works best when it is one worker inside a process, not the whole process.

## My Four-Part Workflow

I use the same four-part structure for most tasks:

1. **Capture** the raw input in one place.
2. **Classify** the input into a small number of categories.
3. **Draft** the response or document with a constrained prompt.
4. **Review** before anything leaves my hands.

The constraint matters more than the model. A narrow prompt with clear rules beats a clever prompt with unlimited freedom.

### 1. Capture: One Inbox, Not Five

I send everything to one capture point. For messages, that is a shared email folder. For notes, it is a single Notion database. For files, it is one Airtable table with a status field.

The rule is simple: if a task cannot be found in one place, it does not exist. This removes the mental tax of searching Slack, email, browser tabs, and voice notes.

I also add three fields to every captured item:

- Source
- Requested outcome
- Owner

That is enough structure to automate routing without building a complicated system.

### 2. Classify: Small Labels, Clear Boundaries

I use five labels, and I do not add more unless I have a painful reason:

- Reply needed
- Draft needed
- Research needed
- Log only
- Escalate

Classification happens before generation. If the item is “log only,” no AI is called. If it is “escalate,” a human handles it. This prevents the common mistake of using AI to polish work that should have been rejected or forwarded.

A simple classifier prompt looks like this:

> Read the message. Choose exactly one label from this list: Reply needed, Draft needed, Research needed, Log only, Escalate. Return only the label and one sentence explaining why.

That one sentence is useful. It gives me an audit trail when the label is wrong.

### 3. Draft: Constrained Prompts Beat Clever Prompts

I do not ask AI to “write a great email.” I ask it to perform one bounded job.

For a customer reply, my prompt includes:

- The original message
- The approved answer from my knowledge base
- The desired tone
- The maximum length
- A list of phrases I do not use
- A requirement to flag missing information

A typical prompt:

> You are drafting a reply to a customer support message. Use only the approved answer below. Keep the reply under 120 words. Do not promise refunds, timelines, or policy exceptions. If the approved answer does not fully answer the message, write NEEDS_HUMAN_REVIEW at the top. Do not invent details.

The approved answer matters. I keep a small library of verified responses in Notion. When the product changes, I update the library first. The AI is not the source of truth; it is the formatter.

### 4. Review: Human Approval Is Part of the Workflow

I never publish AI output directly. The review step is where most of the value is created, because it is where bad assumptions get caught.

My review checklist is short:

- Is every claim supported by the source or approved answer?
- Does the tone match the recipient?
- Is there a hidden commitment, such as a deadline or refund?
- Would I sign my name to this?

If the answer to the last question is no, I rewrite it by hand.
