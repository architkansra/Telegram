# AI agent workflows

# How I Structure AI Agent Workflows That Actually Finish the Job

I spent the first three months of building with AI agents chasing one failure mode: the agent would start confidently, do three things, then quietly stop making progress while pretending it was still working. No error. No crash. Just a loop of "let me try that again" with no real output.

That's the problem I want to talk about, because most agent tutorials stop at "give it tools and a goal." That's enough for a demo. It's not enough for work I'd trust.

## The shape I use now

Every agent workflow I run has four parts, in this order:

1. A single, narrow goal statement (one sentence, no "and")
2. A tool allowlist (only the tools that goal needs)
3. An explicit exit condition the agent can check itself
4. A human checkpoint before anything irreversible

Let me walk through why each one matters and how I actually implement them.

## 1. The goal statement is the contract

"Research competitors and write a market report" is not a goal. It's two goals stitched together, and the agent will usually do the first half well and the second half badly.

I write goals like: "Return a list of 5 competitors with pricing, source URLs, and one sentence on positioning, saved to `competitors.json`."

Notice what's in there: a count (5), a schema (pricing, source URLs, positioning), a format (JSON), and a destination (filename). The agent can check itself against every item. When I leave any of these out, quality drops. When I leave the count out, I get 12 entries, 3 of which are hallucinated.

## 2. Tool allowlists beat "give it everything"

I used to hand agents 15 tools and let them pick. They picked wrong. Not often, but enough that I couldn't trust outputs.

Now I group tools into profiles and pass only the profile the task needs:

- `read_only`: web search, file read, calculator
- `write_local`: file write, append, CSV
- `write_external`: email send, API post, database insert

The read-only profile is the default. I escalate deliberately. This sounds obvious, but it took me two incidents — one where an agent "cleaned up" files it shouldn't have touched — to make it a rule rather than a preference.

One concrete number: switching from "all tools available" to scoped profiles cut my retry rate from roughly 1 in 4 runs to about 1 in 15.

## 3. Exit conditions the agent can verify itself

This is the piece most people skip. I give the agent a checklist it must complete before declaring done:

```
Before finishing, verify:
- Output file exists and is valid JSON
- Exactly 5 entries
- Each entry has all 4 required fields
- No field is empty
- Source URLs resolve (HTTP 200)
```

I put this in the system prompt and also check it myself in code after the run. The agent's self-check catches obvious failures early. My code check catches the subtle ones. Both are needed — the agent overestimates its own success roughly 30% of the time in my experience.

## 4. The human checkpoint

Anything that leaves my machine or costs money goes through a checkpoint. The agent prepares the action, writes it to a `pending_actions.json` file, and stops. I review, approve or edit, then a separate script executes.

This adds maybe 2 minutes per workflow. It has saved me from three bad emails and one wrong API call that would have overwritten production data.

## A real example end-to-end

Here's a workflow I run weekly to monitor a competitor's pricing page:

1. Agent gets goal: "Extract current pricing tiers from [URL], compare to `last_known.json`, output diff to `pricing_diff.json`."
2. Tools: `read_only` profile only (fetch URL, read file, write file).
3. Exit check: file exists, valid JSON, diff has `added`, `removed`, `changed` arrays.
4. Checkpoint: I review the diff. If a price dropped more than 20%, I get a Slack message instead of auto-posting.

Total runtime: about 90 seconds. My involvement: 30 seconds of review. Failure rate in the last four months: zero complete failures, two cases where the diff was wrong because the page layout changed (caught at step 4).

## The honest limitation

This structure works for tasks with a clear, checkable output. It falls apart for open-ended work — "improve this codebase," "make the copy better," "research what's happening in this space." For those, I still use agents, but I break them into sub-goals manually and review more often. I haven't found a way to automate the judgment part, and I'm skeptical of anyone who claims they have.

## What I'd start with

If you're building your first agent workflow, don't start with a complex one. Pick a task you already do manually that has a clear output format — a data extraction, a report, a file transformation. Give it a goal statement with a count and a schema. Scope the tools. Add the exit checklist. Run it 10 times before you trust it.

The agents that work aren't smarter than the ones that fail. They're just more constrained.
