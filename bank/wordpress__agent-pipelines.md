# Agent pipelines

# How I Built an Agent Pipeline That Runs My Content Workflow

I spent three months running a content operation by hand before I admitted the obvious: most of the work was mechanical, and I was the bottleneck. Research, drafting, formatting, scheduling — each step was small, but the handoffs between them ate hours. An agent pipeline fixed that. Not perfectly, but enough that I now spend my time on judgment instead of shuffling text between tabs.

## What an agent pipeline actually is

Strip the hype away and an agent pipeline is just a chain of small, specialized steps where each step's output becomes the next step's input. The "agent" part means a step can make a decision — call a tool, retry, branch — instead of blindly passing data forward. That distinction matters. A plain script moves data. An agent decides what to do with it.

The pipeline I run has five stages: intake, research, draft, review, and publish. Each stage is a separate agent with a narrow job and its own prompt. Narrow is the keyword. The moment I gave one agent two jobs, quality dropped and I couldn't tell which job it was failing.

## The shape of mine

Here is the actual flow, with the tools I use named specifically:

1. **Intake agent** — reads a topic brief from a Google Sheet row, checks it against a blocklist of topics I've already covered, and writes a structured task card (title, angle, target length, internal links to include). I use a simple Python script plus an LLM call; no framework needed here.
2. **Research agent** — takes the task card, runs three to five web searches, fetches the top results, and writes a short evidence file: claims with source URLs and a note on confidence. I cap it at five sources. More than that and the draft agent gets confused.
3. **Draft agent** — writes the post from the evidence file and task card. It must include at least two of the provided internal links and hit a word range I set in the task card.
4. **Review agent** — checks the draft against a checklist: no unsupported claims, links present, length in range, tone matches my style guide. It returns a pass or a list of specific fixes.
5. **Publish agent** — takes the approved draft, formats it as markdown, and pushes it to WordPress via the REST API as a draft post. Never auto-publishes. A human clicks publish.

Between stages I store state in a single JSON file per task. That file is the source of truth. If a stage crashes, I re-run from that stage instead of starting over. That one decision saved me more debugging time than anything else.

## Step-by-step build

I built it in this order, and I'd do it again:

- **Week one: stages as separate scripts.** No orchestration, no shared memory. I ran them manually and copy-pasted outputs. This proved the concept and showed me where the prompts were weak before I automated the glue.
- **Week two: shared state.** I defined the JSON schema first — task_id, stage, inputs, outputs, status, errors — then rewrote each script to read and write that file. The schema took one afternoon and prevented a month of refactoring.
- **Week three: retries and branching.** The review agent failing doesn't mean the draft is trash. I added a loop: review fails → send the fix list back to the draft agent → re-review, max three iterations. After three failures, the task goes to a "needs human" queue.
- **Week four: scheduling and monitoring.** A cron job picks up tasks in "intake ready" state and runs the pipeline. I added a Slack webhook that pings me only on failure or on the "needs human" state. Silence means it's working.

## Where it broke

Twice, badly.

First, the research agent started hallucinating source URLs — plausible-looking links that pointed nowhere. I caught it because the review agent's checklist included "verify every URL resolves." I added a cheap HTTP check in the research stage itself, before the draft ever saw the evidence. The fix cost ten lines of code.

Second, the draft agent drifted in voice. Over a month, posts started sounding generic because the prompt's style examples were too few. I fixed it by adding five real posts of mine to the prompt as few-shot examples and by having the review agent score "sounds like the author" as a pass/fail criterion. That's subjective, but a pass/fail judgment from an LLM is good enough to catch drift.

## When not to use one

A pipeline is the wrong tool when the work needs a single sustained judgment — like deciding the angle for a flagship essay, or negotiating with a client. I tried automating the intake angle selection once and the results were bland. The intake agent now proposes three angles and I pick. That's a deliberate human checkpoint, and it's the only place I haven't tried to remove myself.

## What I'd tell you to do first

Pick one workflow you do at least twice a week. Map the stages on paper. Build each as a standalone script before you connect anything. Add state files before you add scheduling. And put one human checkpoint where bad output would hurt most — for me that's the final publish click.

The pipeline doesn't make me faster at thinking. It makes me faster at everything else, which is most of the job.
