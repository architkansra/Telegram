# Agent pipelines

# How I Build Agent Pipelines That Don't Drift Mid-Run

I have shipped four agent pipelines into production so far, and the pattern that survived contact with real users is boring on purpose. The first one I built was a clever graph with seven conditional branches and a self-critique loop. It demoed beautifully. It also cost eleven dollars per successful task and hung on retry storms. The version I run now has four steps, a hard timeout, and a human handoff at the end. It costs about forty cents per task and fails cleanly. This post is the checklist I wish I had before the first one.

## The shape I standardize on

Every pipeline I build now follows the same four-stage shape, regardless of the domain:

1. **Parse** — turn the raw request into a typed object with a schema I control.
2. **Plan** — let the model propose a numbered list of tool calls, but nothing executes yet.
3. **Execute** — run the plan with a per-step budget, one tool at a time, with a retry cap of two.
4. **Verify** — a separate, cheaper model checks the result against the original request and either approves, rejects with a reason, or escalates.

The reason for splitting plan and execute is that I want a human-readable artifact I can log and replay. When a pipeline misbehaves, the plan is the first thing I inspect. If the plan looks wrong, the bug is in planning. If the plan looks right but the output is wrong, the bug is in execution or the tool contract. That split alone cut my debugging time roughly in half.

## The tools I reach for

I use LangGraph for orchestration because the state machine model maps cleanly onto the four stages, and the checkpointing lets me resume a run after a crash instead of restarting from the top. For schemas I use Pydantic with strict mode, not the loose default, because agent outputs will happily invent fields if you let them. For tracing I wire OpenTelemetry into every tool call with a span name that includes the tool name and the attempt number. For storage I keep two things in Postgres: the full run trace as JSONB, and a small `runs` table with columns `id`, `status`, `cost_cents`, `started_at`, `finished_at`. Redis holds idempotency keys per tool call so a retried step never charges a customer twice.

The model split matters more than people expect. I use a strong model for plan and verify, and a cheaper, faster model for the mechanical execute steps. In my last measured week the strong model handled roughly fifteen percent of token volume and the cheap model handled the rest. That ratio is what keeps the per-task cost near forty cents.

## Hard limits I set on day one

- **Per-step timeout of twelve seconds.** Anything slower is a tool design problem, not a retry problem.
- **Retry cap of two with exponential backoff starting at four hundred milliseconds.** Three strikes and the run escalates to a human queue instead of looping.
- **Token budget of eight thousand for plan plus verify combined.** If the planner needs more than that, the request is too big and should be decomposed upstream.
- **Max four tool calls per plan.** I have never seen a reliable pipeline that needed more, and forcing the limit makes the planner prioritize.

## The verify step is the part I almost skipped

I resisted adding verify for the first two pipelines because it felt like doubling the cost. I was wrong. Verify catches three failure modes that execute alone cannot: the model calling the right tool with the wrong argument, the model producing a confident but ungrounded summary, and the model silently dropping a constraint from the original request. My verify prompt is short and specific: it receives the original request, the plan, and the final output, and must return one of `approve`, `reject:<reason>`, or `escalate`. It is not allowed to suggest fixes. Fixing is the planner's job on the next attempt.

## Where I still lose time

The honest limitation: non-determinism in tool outputs. If a tool returns slightly different shapes across calls, the downstream parse step breaks in ways that look like model failures. I have spent whole afternoons chasing what turned out to be a JSON key rename in a third-party API. My mitigation is contract tests on every tool wrapper that run in CI against recorded responses, but they only catch drift I have seen before. Anything new still bites me. If I were starting over, I would version every tool response schema the way I version database migrations, and I would make the parser reject unknown fields by default instead of ignoring them. That single change would have saved me weeks.

## The one metric I watch

Cost per successful task, not cost per call. A pipeline that is cheap per call but fails forty percent of the time is expensive. I log it as `cost_cents / successful_runs` per week and I do not ship a change that moves it the wrong way without a written justification. It is the only number that has consistently predicted whether a pipeline survives its second month.
