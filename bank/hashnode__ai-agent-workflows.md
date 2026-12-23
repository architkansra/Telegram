# AI agent workflows

# How I Build AI Agent Workflows That Don't Fall Apart at Step Three

Most of my agent projects fail in the same place: step two or three. The model does something clever, the output looks right, and then a downstream step receives garbage because nobody validated the handoff. After burning through a few weekend prototypes, I stopped treating agents like chatbots and started treating them like unreliable microservices. That shift changed everything.

Here is the workflow I now use for any multi-step agent task, whether it is pulling data, making decisions, or triggering actions.

## The Core Pattern: Plan, Act, Verify

Every agent I ship follows the same three-phase loop:

1. **Plan** — The agent reads the task, the available tools, and the expected output schema. It returns a plan as structured JSON, not prose.
2. **Act** — The agent executes one step at a time. One tool call per step. No parallel fan-out unless I have explicitly tested that path.
3. **Verify** — A separate lightweight check (sometimes a different model, sometimes a regex or schema validator) confirms the output shape before it moves to the next step.

The verify step is the part most people skip. It is also the part that determines whether the whole thing survives a Tuesday evening run with no human watching.

## A Concrete Example

Say I want an agent that monitors a set of RSS feeds, summarizes new articles, and posts a digest to a Slack channel. The naive version looks like this:

- Feed agent fetches articles.
- Summarizer agent condenses them.
- Poster agent sends to Slack.

That breaks because the summarizer occasionally returns 2,000 words, or the poster receives an empty string and posts nothing, or the fetcher returns HTML instead of text. The Slack channel gets a mess.

My version looks like this:

**Step 1 — Fetch.** A tool function pulls articles using `feedparser` and returns a Python list of dicts: `{"title", "url", "published", "raw_text"}`. Raw text is capped at 4,000 characters. If a feed is dead, it logs and skips. No agent creativity here — just code.

**Step 2 — Filter.** An agent receives the list and decides which articles are relevant to the digest topic. It returns a JSON array of indices. I validate that the indices are in range and that the array is non-empty. If it returns empty, the run stops early and logs "no relevant articles." That is a valid outcome, not a failure.

**Step 3 — Summarize.** For each selected article, an agent produces a summary under 150 words. I cap the output with a schema validator. If it exceeds 150 words, I truncate and flag it. If it is under 30 words, I retry once with a stricter prompt. If it still fails, I drop the article and move on.

**Step 4 — Compose.** An agent assembles the final digest message. I do not let it invent formatting. It fills a template: title, three bullet points per article, source link. I validate the template with a regex before sending.

**Step 5 — Post.** A tool function sends the message to Slack via webhook. If the payload exceeds Slack's 40,000-character limit, it splits into chunks. If the webhook returns anything other than 200, it retries twice with backoff, then alerts me.

Five steps. Three of them are agents. Two are plain code. That ratio is intentional.

## Tools I Actually Use

- **LangGraph** for orchestration when the workflow has branching or retry logic. Its state machine model maps cleanly to the plan-act-verify loop.
- **Pydantic** for every agent output that crosses a step boundary. If the model returns something that does not parse, the step fails fast instead of poisoning downstream state.
- **Tenacity** for retries with exponential backoff on tool calls and model calls. Three retries is my default. Five is too many — it burns tokens and hides real errors.
- **A separate cheap model for verification.** I often use a smaller model (think GPT-4o-mini or Claude Haiku) to check the output of a more capable model. The verifier asks: "Does this JSON match this schema? Does this summary contain claims not present in the source?" It costs pennies and catches a surprising number of hallucinations.

## The Honest Limitation

The trade-off is latency. A five-step pipeline with verification at each boundary takes 15–40 seconds per run. If you need sub-second responses, agents are the wrong tool. I have tried collapsing steps, and every time I do, the error rate climbs and debugging gets harder because failures are entangled. The slow version is the reliable version.

## What I Would Tell My Past Self

Start with the verification layer. Write the schema validators and the retry logic before you write a single prompt. The prompts are the easy part. The hard part is making sure that when the model inevitably produces something weird at 2 AM, your system either recovers gracefully or fails loudly — never silently.
