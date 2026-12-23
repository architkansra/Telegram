# AI workflows

# How I Built a Three-Step AI Workflow That Actually Saves Me Two Hours a Day

I spent four months running every task through a single chat window before I realized the bottleneck was me, not the model. I was pasting context, copying outputs, reformatting, and pasting again. The fix was not a better prompt. It was a workflow.

Here is the exact setup I use now for research, drafting, and review. It is boring. It works.

## The three stages

I split work into three stages, each handled by a different call. The reason is simple: one giant prompt produces mushy output, and I end up rewriting everything anyway.

**Stage one: extraction.** I feed a source document into a model with one job only. Pull out facts, quotes, numbers, and named entities. Nothing else. The prompt is roughly this:

> "Read the attached text. Return a JSON list of facts. Each item: {claim, source_quote, confidence 1-5}. Do not summarize. Do not add interpretation."

I run this on anything longer than 800 words. Shorter than that, I skip extraction and go straight to drafting.

**Stage two: drafting.** I take the extracted JSON and feed it into a second call with a structural template. For an article that is: headline options (three), intro (two sentences), three section headers, body under each header (120-180 words), conclusion (three sentences). The template constrains the model. Constrained models hallucinate less.

**Stage three: audit.** A third call checks the draft against the extracted facts. Its only job is to flag sentences that introduce claims not present in the JSON. I ask it to output a list of flagged sentences with the reason. I then decide whether to keep, cut, or verify each one.

## The numbers

Extraction call: about 40 seconds on a 3,000-word source. Drafting: 25 seconds. Audit: 15 seconds. Total under two minutes of model time. Before this workflow, the same task took me roughly 45 minutes of manual reading and outlining. After: about 15 minutes of editing the draft and verifying flagged claims. That is the two hours saved.

## The tools

I use a plain text editor for the template files. Each stage has its own saved prompt file, named stage1-extract.md, stage2-draft.md, stage3-audit.md. I keep them in a folder with the project. The interface I use supports system prompts and file attachments. I tried chaining them through a script with an API, but for my volume the manual copy-paste between windows is fine. The script saved maybe 30 seconds and cost me an afternoon debugging JSON parsing. Not worth it for me.

## The one honest limitation

The audit stage catches missing context, not wrong context. If the extraction step misread a number, the audit will not catch it, because it only compares the draft to the extraction, not the extraction to the source. I handle this by spot-checking three random facts per document against the original text. It takes 90 seconds and it is the only part of the workflow I cannot automate.

## What I would tell a beginner

Do not start with automation. Start with three prompt files and a copy-paste habit. Measure how long each stage takes you manually for five runs. If you are still spending more time moving text than thinking, then write the script. Most people skip the measuring step and build infrastructure for a problem they have not actually felt yet.

The workflow above is not clever. It is just separated. Separation is the entire trick.
