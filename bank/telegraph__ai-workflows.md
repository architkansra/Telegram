# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months trying to make AI useful for my actual work. Not the "write me a poem" stuff. The repetitive, decision-heavy tasks that eat Tuesday mornings: research synthesis, first-draft content, data cleanup, client reporting.

Most people prompt once, get mediocre output, and quit. The breakthrough isn't better prompts—it's chaining them.

## The Architecture That Worked

I run three distinct layers, each with a specific model and purpose:

**Layer 1: Ingestion (GPT-4o / Claude 3.5 Sonnet)**
Raw input lands here—PDFs, transcripts, messy spreadsheets, email threads. One prompt template: "Extract every specific claim, number, name, and decision from this source. Output as structured JSON with source references." Cost: ~$0.03 per 10-page document.

**Layer 2: Synthesis (Claude 3.5 Sonnet)**
Takes the JSON from Layer 1 plus my project context (a 2,000-word brief I maintain per client). Prompt: "Using only the extracted facts and the context brief, produce a structured analysis matching this outline: [outline template]. Flag any contradictions or gaps." This is where hallucinations die—nothing enters that wasn't in Layer 1 output.

**Layer 3: Formatting (GPT-4o-mini)**
Takes the synthesis and applies the client's voice guide, template, and style rules. Output goes straight to Notion via API. Cost: ~$0.002 per report.

Total pipeline cost per client deliverable: $0.18–$0.45. Time: 4 minutes of my oversight versus 3–4 hours manual.

## The Concrete Stack

- **Orchestration**: n8n (self-hosted on a $6/month VPS). I tried Zapier and Make—n8n handles conditional branching and error retries without fighting me.
- **Context storage**: Notion databases with a fixed schema. Every client gets a "Context Brief" page I update monthly. The workflow pulls this via API each run.
- **Human checkpoints**: Two. After Layer 1 (spot-check 3 extractions), after Layer 2 (verify the synthesis matches the outline). I skip Layer 3 review entirely—it's deterministic.
- **Error handling**: Each layer writes raw input/output to a Postgres log. When something breaks, I replay from the failed layer with one click.

## One Workflow: Weekly Client Reporting

**Input**: 4–7 source documents (analytics exports, CRM dumps, meeting transcripts)
**Output**: 2-page executive summary + appendix

**Steps**:
1. Drop files in Google Drive folder → triggers n8n webhook
2. Layer 1 processes each file in parallel (4 workers, ~90 seconds total)
3. Layer 2 synthesizes across all sources using the client's Context Brief
4. Layer 3 formats to the client's Notion template
5. Slack notification with link + any flags from Layer 2

**My actual involvement**: 3 minutes reviewing flags. The rest runs while I'm on a call.

## The Honest Trade-off

This breaks when the task requires *judgment* not in the Context Brief. Example: a client's strategy pivot that contradicts last month's brief but hasn't been documented yet. The workflow faithfully applies the old brief. I've learned to treat the Context Brief as a living contract—if it's not updated, the output is wrong. No model fixes stale context.

I also hit a ceiling at ~15 concurrent workflows on the $6 VPS. Beyond that, queue times spike. Vertical scaling (bigger VPS) works; horizontal (more workers) needs Redis queue setup I haven't bothered with yet.

## What Didn't Work

- **Single monster prompts**: Tried stuffing everything into one 4,000-token prompt. Debugging was nightmare. Layer separation lets me swap models per task.
- **LangChain / LlamaIndex**: Added abstraction layers I didn't need. n8n's HTTP nodes + raw API calls are simpler and observable.
- **Local models (Llama 3.1 70B)**: Tried on a 48GB Mac Studio. Inference at 8 tokens/second made the pipeline 10x slower. Not worth the privacy gain for my use case.

## The Metric That Matters

Not tokens per dollar. Not latency. **Intervention rate**—how often I must step in to fix something before delivery.

My target: under 5%. Currently at 3.2% across 140 runs last month. Most interventions are Context Brief gaps, not model errors.

---

*If you build this, start with one workflow, one client, and a Context Brief you're willing to maintain weekly. The orchestration tool doesn't matter nearly as much as the discipline to keep context current.*
