# AI workflows

# AI Workflows That Run My Online Earnings

I run a small content operation that brings in about $4,000 a month, and most of the production happens through AI workflows I built myself. I do not write every draft from scratch anymore. I build pipelines that move a topic from idea to published article with minimal manual intervention.

Here is the exact setup.

## The tools I use

- Perplexity for research and source gathering  
- Claude for long-form drafting  
- Make (formerly Integromat) for connecting apps and moving files  
- Notion for tracking jobs and client feedback  
- Google Docs for final client delivery  

I pay roughly $60 a month across these subscriptions. That is my entire software overhead.

## The workflow, step by step

**Step 1: Intake.** A client sends me a topic and a target word count through a Typeform. The response lands in a Notion database I use as my job board.

**Step 2: Research.** I open Perplexity, paste the topic, and ask it to return five verifiable sources with quotes. I copy the best three into a research note.

**Step 3: Outline.** I feed the research note into Claude with a prompt that asks for a blog outline with H2 headings, a target reading level of eighth grade, and a specific tone instruction based on the client’s brand voice.

**Step 4: Drafting.** I paste the approved outline back into Claude and generate the full draft in sections—introduction, body, conclusion—so the model does not lose coherence at longer lengths.

**Step 5: Routing.** Make watches my Notion database. When I mark a draft as “ready for review,” it automatically creates a Google Doc, pastes the text, and emails the client a shareable link.

**Step 6: Payment.** The client replies with approval. I send an invoice through Stripe, and the money hits my account within two business days.

I process about ten articles per week using this loop. My active time per article is roughly twenty minutes—mostly fact-checking and light editing. The rest is handled by the pipeline.

## The honest limitation

The trade-off is quality drift. AI drafts tend to flatten voice and repeat phrases if I do not intervene, so I spend those twenty minutes adding client-specific examples and cutting generic transitions. If I skip that step, clients notice within two revisions, and the time I saved on drafting gets eaten up by edits.

Build the workflow once, tune the prompts, and the system keeps running while you focus on the parts that actually require human judgment.
