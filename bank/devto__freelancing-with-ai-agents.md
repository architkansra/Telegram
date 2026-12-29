# Freelancing with AI agents

# How I Use AI Agents to Handle Freelance Client Work

I run a solo freelance business writing technical documentation and cleaning messy datasets. Most of my revenue comes from repeat clients who need the same type of deliverable on a regular schedule. I used to do every draft manually. Now I delegate the repetitive parts to AI agents.

## My agent stack

I use four tools in a fixed pipeline:

- **Typeform** to collect client briefs
- **n8n** to orchestrate the workflow
- **OpenAI API** for reasoning and drafting
- **Google Docs** for final delivery and version history

I also connect a Slack channel to n8n so I get notified when an agent finishes a draft or hits an error.

## The workflow step by step

1. **Brief capture.** The client submits a Typeform with the topic, target word count, tone, and any reference URLs. Each submission triggers an n8n workflow.
2. **Research pass.** An agent pulls the reference URLs, summarizes key points, and saves them to a Google Doc. I set a hard limit of three sources per brief to prevent scope creep.
3. **Outline generation.** A second agent produces a five-section outline based on the research summary. The outline gets posted to my Slack channel for approval.
4. **Draft writing.** Once I approve the outline, a third agent writes the first draft. I instruct it to output Markdown and avoid inventing statistics.
5. **Human QA.** I read the full draft, fix hallucinations, and adjust the voice. I never send client work without reading it first.
6. **Delivery.** I copy the final text into a Google Doc, share it with the client, and archive the n8n execution log.

## Numbers that matter

Before agents, a standard 1,200-word technical article took me about five hours: one hour of research, one hour of outlining, and three hours of drafting. With the agent pipeline, I spend roughly 90 minutes total—mostly on QA and formatting. I charge $150 per article, so my effective hourly rate moved from $30 to $100. I can comfortably handle four clients on the same cycle without missing deadlines.

API costs run about $1.20 to $2.00 per article depending on length, which I treat as a cost of goods sold rather than overhead.

## The honest trade-off

Agents hallucinate. They will invent case studies, misattribute quotes, and cite URLs that do not exist. The time I save on drafting is partially offset by mandatory fact-checking. I treat every agent output as an untrusted first draft, not a finished product. If I skip the QA step, I risk delivering incorrect information to a client, which damages trust faster than any speed gain repairs.

## Pricing and positioning

I do not tell clients I use agents unless they ask. I sell outcomes and deadlines, not methodology. When a client requests rush delivery, the agent pipeline lets me say yes without doubling my workload. For one-off projects with highly specialized subject matter, I still work manually because building a custom agent prompt takes longer than writing the piece myself.

If you freelance in a repeatable niche—copywriting, data entry, basic coding tasks, transcript cleanup—an agent pipeline can protect your margins. Just budget time for quality control, and never let an agent send work to a client on its own.
