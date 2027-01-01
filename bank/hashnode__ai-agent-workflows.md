# AI agent workflows

# Building a Multi-Agent Content Workflow I Can Trust

I stopped publishing drafts manually. Instead, I run a small team of AI agents that research, write, and review content before it ever reaches my calendar. The system is not fully autonomous, and it does not replace my judgment. What it does is handle the repetitive loop of gathering sources, structuring an outline, and catching basic style errors so I spend my time on decisions, not copy-pasting.

Here is how I built it, what it costs, and where it still breaks.

## The three agents I actually use

I divided the workflow into three specialized roles. Each agent has one system prompt, one job, and one output format.

**Agent 1: Researcher**
Input: a topic keyword.
Output: a JSON bundle with eight source URLs, one-sentence summaries, and publication dates.

I point it at a search API and a lightweight scraper. It returns the top eight results it can access. If fewer than four sources load, the run aborts and flags the topic as thin.

**Agent 2: Writer**
Input: the research bundle from Agent 1 plus a content brief.
Output: a markdown draft between 800 and 1,200 words.

The brief specifies the audience, the target keyword, and the required sections. The writer is instructed not to invent statistics and to cite claims using inline source references.

**Agent 3: Editor**
Input: the draft from Agent 2.
Output: a pass/fail verdict plus a list of required changes.

It checks against a twelve-point style checklist I maintain in a separate file. Items include sentence length, passive voice, headline casing, and whether every claim has a citation. If it fails, the draft goes back to Agent 2 for one revision. If it fails twice, a human gets notified.

## How the pieces connect

I orchestrate the agents with a state machine written in Python. The flow looks like this:

1. Trigger: I push a topic to a queue.
2. Researcher runs and writes results to a shared store.
3. Writer reads the store and produces a draft.
4. Editor reads the draft and returns a verdict.
5. If passed, the draft moves to a review folder. If failed, the writer revises once.
6. A human opens the review folder, makes final edits, and schedules publication.

I use Redis as the queue and shared store because LLM calls occasionally time out, and I do not want to lose a halfway-complete research bundle when a network error happens. Each agent call has three retries with exponential backoff. On the fourth failure, the whole run stops and sends an alert.

## Concrete numbers from running it

- **Cost per finished article:** roughly $0.35 to $0.60 in API tokens, depending on topic length.
- **Time from trigger to human-ready draft:** usually under four minutes.
- **Human edits required:** I rewrite about 20 percent of the draft, mostly transitions and the introduction.
- **Failure rate:** about one in twelve runs hits a hard stop because of missing sources or repeated editor rejections.

I track these numbers in a simple spreadsheet so I know when the cost per article drifts upward or when a particular agent prompt needs tuning.

## The honest limitation

The biggest trade-off is traceability. When the editor flags a factual error, it can be hard to tell whether the mistake came from the researcher’s summary, the writer’s interpretation, or a hallucinated citation. Because the agents pass context through a shared store, a single bad source can poison the final draft without any one agent “knowing” it failed. I still fact-check every statistic by hand before publishing, which means the system saves time on drafting but not on verification.

## What I would change next

If I were rebuilding this today, I would add a dedicated
