# AI agent workflows

# I Built a 4-Step AI Agent Workflow That Cuts My Client Research Time by 70%

I spent about six months running an AI agent workflow that actually holds up in production. Not a demo. Not a Twitter thread. A real system I use every week to research, draft, and QA client deliverables for my consulting work. Here's exactly how it's built, what it costs, and where it breaks.

## The Problem I Was Solving

I consult on go-to-market strategy for SaaS companies. Every new engagement requires me to ingest 8 to 15 source documents — competitor pages, pricing docs, customer interviews, market reports — and produce a structured research brief. Before agents, this took me roughly 12 hours per client. After, it takes about 3.5 hours. The difference isn't magic. It's that I stopped asking one model to do everything and split the work across specialized agents with hard handoffs.

## The 4-Agent Architecture

**Agent 1: Ingestor**
- Tool: Python script using `unstructured` library + LangChain document loaders
- Job: Pull URLs, PDFs, and pasted text into clean markdown chunks
- Output: A single `research-corpus.md` file with source tags on every paragraph
- Runtime: ~4 minutes for 15 documents

**Agent 2: Extractor**
- Model: Claude 3.5 Sonnet via API
- Prompt: Structured extraction template asking for pricing, positioning claims, customer segments, feature lists, and gaps
- Output: JSON with 6 fixed keys, one per category
- Runtime: ~2 minutes
- Cost: Roughly $0.40 per run at current API pricing

**Agent 3: Synthesizer**
- Model: GPT-4o
- Prompt: Takes the JSON, compares across sources, flags contradictions, ranks themes by frequency
- Output: A 600-900 word narrative brief with inline citations back to source tags
- Runtime: ~90 seconds
- Cost: ~$0.25 per run

**Agent 4: QA Agent**
- Model: Claude 3.5 Sonnet
- Prompt: Checks every claim in the Synthesizer output against the original corpus. Flags anything not directly supported. Scores overall confidence 1-10.
- Output: Annotated brief with `[UNSUPPORTED]` tags and a confidence score
- Runtime: ~1 minute
- Cost: ~$0.20 per run

Total cost per client research brief: under $1.00 in API spend. Total runtime: under 9 minutes of compute, plus my 3.5 hours of review and editing.

## The Critical Design Decision: Hard Handoffs

The biggest mistake I made early on was letting agents talk to each other in free-form. Agent 2 would output a narrative, Agent 3 would misread it, and by Agent 4 the errors had compounded. The fix was strict typed handoffs. Agent 2 outputs only JSON. Agent 3 reads only that JSON. Agent 4 reads only the corpus plus Agent 3's output. No conversational memory between agents. No shared context window. Each agent gets exactly what it needs and nothing more.

This alone cut my error rate from roughly 30% of claims being hallucinated or unsupported to under 5%.

## The Prompt Templates That Matter

I'm not going to dump 500 lines of prompts here. But the three patterns that made the biggest difference:

**1. Forced citation format.** Every claim in Agent 3's output must include a source tag like `[SRC-7]`. If the model can't cite it, it must write `[NO SOURCE]` instead of making something up. This single instruction reduced unsupported claims dramatically.

**2. Explicit "I don't know" permission.** Each prompt includes: "If the source material does not contain enough information to answer a question, write INSUFFICIENT DATA and move on. Do not infer." Models default to helpfulness. You have to explicitly license them to abstain.

**3. Confidence scoring as a number, not a word.** Agent 4 outputs a 1-10 confidence score. Words like "high" or "moderate" are useless. A 7 means something specific: 7 of 10 claims are well-supported. I can act on that.

## What I Actually Do With the Output

The agent system produces a first draft. It is not the deliverable. I spend 3.5 hours reading, verifying, restructuring, and adding my own analysis. The agents handle the mechanical extraction and first-pass synthesis. I handle judgment, framing, and client-specific context. If I let the agents write the final brief, the quality drops to something I wouldn't put my name on.

## The Honest Limitation

Here's the trade-off nobody talks about. This workflow works because my inputs are relatively structured — web pages, PDFs, interview transcripts. When I tried running the same system on messy data — Slack threads, half-finished Notion docs, voice memos with no transcripts — the Ingestor chokes, the Extractor hallucinates categories, and the whole thing falls apart. I now spend 20-30 minutes cleaning inputs before running the pipeline. If your data is messy, budget that time. The agents don't fix bad inputs. They amplify them.

## Cost and Tooling Summary

| Component | Tool | Monthly Cost (at ~15 runs) |
|---|---|---|
| Ingestor | Python + unstructured | Free (self-hosted) |
| Extractor | Claude 3.5 Sonnet API | ~$6 |
| Synthesizer | GPT-4o API | ~$4 |
| QA Agent | Claude 3.5 Sonnet API | ~$3 |
| Orchestration | Simple Python script, no framework | Free |
| **Total** | | **~$13/month** |

I deliberately avoided LangChain, CrewAI, or AutoGen for orchestration. A 120-line Python script with `subprocess` calls and file I/O is easier to debug, easier to version control, and easier to hand to a colleague. Frameworks add abstraction I don't need at this scale.

## What I'd Do Differently Starting Over

1. **Start with the QA agent.** I built it last. It should have been first. Knowing that every claim would be checked changed how I wrote the other prompts.
2. **Log everything.** I now save every intermediate file with timestamps. When an output is wrong, I can trace exactly which agent introduced the error. This took 2 hours to set up and has saved me dozens of hours of debugging.
3. **Set a hard timeout.** Early on, Agent 2 would occasionally hang on a long document. I added a 5-minute timeout per agent. If it times out, I split the input and rerun.

## Is This Worth Building?

If you produce structured research deliverables more than twice a month, yes. The break-even is low — I
