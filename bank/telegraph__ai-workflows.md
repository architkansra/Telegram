# AI workflows

# The Workflow That Cut My Admin Drafting Time in Half

I run a small content studio, and for years the bottleneck was not ideas but the mechanical work between an idea and a first draft. I now use a simple pipeline that turns a one-line topic into a rough draft, a fact-check checklist, and a formatted document. It is not magic, and it does not replace judgment, but it removes about fifteen hours of typing from a typical 40-piece batch.

## The Stack

- **n8n** (self-hosted on a $6/month VPS) for orchestration
- **Airtable** as the input queue, with columns for topic, angle, audience, and target length
- **OpenAI API** using a mid-tier model for drafting
- **Google Docs API** for output
- **Slack** for the final “ready to review” ping

Total running cost is roughly $4 per 40 drafts. Setup took one afternoon.

## The Flow, Step by Step

1. **Intake.** A new row lands in Airtable with the topic, angle, audience, and a word-count target. Nothing else. If the row is missing the angle, a formula column flags it and the row waits.

2. **Prompt assembly.** n8n builds a two-part prompt. The system message locks in voice, banned phrases, and formatting rules. The user message injects the Airtable fields. I keep the system prompt in a versioned text file so changes are tracked, not buried in a node.

3. **Draft generation.** One API call per row, temperature set low (0.3) for consistency. The output is plain Markdown with H2s, a short intro, and a closing section.

4. **Fact-check scaffold.** A second, cheaper call extracts every claim, number, and named entity from the draft into a checklist. This is the part that saves the most time later, because the reviewer now has a list of things to verify instead of hunting through prose.

5. **Delivery.** n8n creates a Google Doc from a template, pastes the draft, appends the checklist at the bottom, and posts the link to a Slack channel named `#drafts-ready`.

## Numbers I Actually Track

- Average draft length: 900–1,200 words
- API cost per draft: about $0.04
- Review time per draft before: ~25 minutes of editing from scratch
- Review time per draft after: ~8 minutes of verification plus light rewriting
- Rejection rate (draft sent back for a full rewrite): about 1 in 12

## The Honest Limitation

The workflow is only as good as the intake row. When the angle field is vague (“something about productivity”), the draft is generic and gets rejected. The system does not fix a bad brief; it accelerates a good one. I have stopped trying to make the model “creative” and instead treat it as a fast first-drafter that needs a sharp human to steer it.

If you build this, spend your effort on the intake form and the review checklist before touching any API node. That is where the real time savings live.
