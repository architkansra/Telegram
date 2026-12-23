# AI agent workflows

# I Built a 4-Step AI Agent Workflow That Replaces My Monday Morning Routine

I used to spend the first ninety minutes of every Monday doing the same mechanical work: skimming overnight emails, pulling metrics from three dashboards, summarizing them, and drafting a status update for my team. It was not hard work. It was just work. So I built an agent workflow to do it, and it has been running for months without me touching it.

This is the exact setup. No framework marketing, no theoretical agent diagrams. Just the workflow, the tools, and what I had to fix along the way.

## The workflow at a glance

The agent runs four steps in sequence, each feeding the next:

1. **Collect** — pull unread emails from a shared inbox, fetch yesterday's metrics from two internal dashboards, and read a shared notes doc where the team logs blockers.
2. **Normalize** — convert everything into a single structured JSON object with fixed fields (sender, subject, priority, metric name, value, blocker text).
3. **Synthesize** — generate a one-page status summary with three sections: wins, risks, asks.
4. **Distribute** — post the summary to a Slack channel and email it to a distro list.

The total runtime is roughly four minutes. The agent only needs to make decisions at step three, where it classifies each item as a win, a risk, or an ask, and at step four, where it decides which risks are urgent enough to tag specific people.

## The tools I actually use

I kept the stack boring on purpose:

- **OpenAI's API** with function calling for the decision steps. I tried a dedicated agent framework first and spent two weeks fighting abstractions. Raw API calls with structured output were easier to debug.
- **n8n** for orchestration. It handles the polling, retries, and error logging. I self-host it on a $6/month VPS.
- **Python scripts** for the dashboard scraping and JSON normalization. About 180 lines total.
- **Slack and Gmail APIs** for distribution.

The reason I mention n8n specifically: it gives me a visual execution log. When the agent does something odd, I can click into the node and see the exact payload. That saved me roughly six hours of debugging in the first month.

## The prompt structure that made it reliable

The failure mode early on was the model hallucinating priorities. It would label a routine metric dip as a "risk" and page someone unnecessarily. Two changes fixed this:

First, I gave it a rubric instead of a vibe. The system prompt contains a table: a metric is a risk only if it dropped more than 15% week-over-week or missed a stated target by more than 10%. Vague instructions produced vague decisions.

Second, I forced a reasoning trace before the final classification. The model must output, in order: the raw fact, the threshold check, the classification. Only after those three lines does it emit the JSON. This cut false positives from roughly one in four runs to about one in twenty.

## What I had to fix that I did not expect

Three things went wrong in the first weeks:

**Email threading.** The inbox has reply chains. My first version summarized every message in a thread separately, producing five summaries of the same conversation. I fixed it by deduplicating on thread ID and only reading the latest message plus the original subject.

**Metric staleness.** One dashboard updates at 6 a.m. If the agent ran at 5:30 a.m., it summarized old numbers. I moved the cron trigger to 6:15 a.m. and added a staleness check: if the data timestamp is older than thirty minutes, the agent skips that source and notes it as missing rather than summarizing stale data.

**Over-verbosity.** The first summaries were 800 words. Nobody reads 800 words on Monday morning. I added a hard token cap in the prompt and a post-processing truncation at 300 words. The useful information did not shrink. The fluff did.

## The honest limitation

This workflow works because the inputs are predictable. Emails, dashboards, and a notes doc have stable formats. The agent is not doing open-ended research or creative work. The moment I tried pointing it at unstructured sources, like raw meeting transcripts, the quality fell apart and I spent more time correcting it than it saved. So I kept the agent's scope narrow and manual for anything open-ended.

If your inputs are messy, clean them first. The agent is not a cleanup tool. It is a compression tool.

## Results after four months

- Monday morning routine: from 90 minutes to about 5 minutes of reading the summary.
- The summary gets read by roughly 70% of the team, based on Slack link clicks.
- I maintain it in about 2 hours per month, mostly prompt tweaks when a dashboard changes format.
- Total cost: under $4 per month in API spend.

The agent did not replace thinking. It replaced gathering. That distinction matters. I still decide what to do about the risks it surfaces. I just start Monday already knowing what they are.
