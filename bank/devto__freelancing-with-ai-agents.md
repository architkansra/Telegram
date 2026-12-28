# Freelancing with AI agents

# I Run a Freelance Business With AI Agents Doing 60% of the Work

Six months ago I stopped pretending I could do every part of my freelance practice by hand. I'm a solo developer who builds internal tools and automations for small businesses. My bottleneck was never the code — it was everything around it: proposals, research, follow-ups, documentation, QA, and the endless context-switching between four clients. I now have five AI agents handling roughly 60% of my weekly hours, and my revenue went up 40% without me working more. Here's the actual setup, what each agent does, and the one trade-off nobody mentions.

## The five agents and what they own

I don't use one "assistant." I use five narrow agents, each with a single job and a written spec. Narrow beats general every time.

**1. Proposal agent.** It reads a client brief (pasted from email) plus my past 12 proposals stored in a markdown folder. It drafts a scoped proposal with line-item estimates, three risk bullets, and a "what I need from you" section. I review and send. Time per proposal dropped from 90 minutes to about 12.

**2. Research agent.** Before any project, it produces a one-page brief: competitor tools, pricing benchmarks, likely integration gotchas for the stack the client named. I used to skip this and pay for it later. Now it's automatic.

**3. QA agent.** After I write code, I paste the diff plus the acceptance criteria. It generates edge-case tests I wouldn't have thought of — especially around empty states and permission boundaries. It catches maybe two real bugs per project. That alone justified the whole experiment.

**4. Documentation agent.** It turns my messy Loom transcripts into clean README sections and changelog entries. Clients actually read these now because they're shorter than what I used to write.

**5. Follow-up agent.** Every Friday it drafts check-in emails for clients with open invoices or stalled projects. I approve or edit. This one quietly recovered about 15% of revenue I was previously leaving on the table through forgetfulness.

## The stack I actually use

Nothing exotic. A chat interface for ad-hoc work, a code editor with inline agent support for the QA and documentation work, and a simple automation tool (I use n8n, but Zapier or Make work) to chain the weekly follow-up. Total tooling cost: under $60/month. The agents are only as good as the context I feed them — a folder of past work, a style guide, and explicit "don'ts."

## The honest limitation

Here's the trade-off: **my output now sounds like me less often than I'd like.** The proposal agent writes cleaner than I do, but it writes "cleaner than everyone." Three clients in a row complimented my "professional tone" — and I realized that's a problem. Distinctive voice is part of why they hired a person. I've started editing the first paragraph of every agent draft by hand, just to put my own fingerprints back in. The agents handle the scaffolding; I own the voice and the decisions. If you let them write the whole thing, you become interchangeable with the next freelancer who bought the same prompts.

## What I'd tell someone starting

Don't automate the parts you're bad at first — automate the parts you're bored by. Boredom is where agents shine and where your quality was already dropping. Start with one agent, one job, one written spec. Measure it for two weeks before adding a second. And keep a folder of your own writing samples — the agents need them more than they need your instructions.
