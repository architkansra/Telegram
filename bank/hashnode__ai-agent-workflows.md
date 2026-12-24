# AI agent workflows

# How I Run Three AI Agent Workflows That Actually Save Me Hours

I spent about four months treating LLMs like fancy search boxes before I understood what an agent workflow actually is. The shift was small but it changed how I work: instead of asking a model to answer a question, I give it a goal, a set of tools, and a stopping condition. Then I let it loop. This article is about the three loops I run every week, the exact structure of each, and the one place where the whole approach still breaks on me.

## What I mean by "agent workflow"

A chat prompt is one shot: you ask, it answers, done. An agent workflow is a loop. The model reads a state, decides an action, calls a tool, observes the result, and repeats until a termination condition is met. The tools are usually boring things: a file reader, a search API, a code runner, a database query. The intelligence is mostly in the loop control, not the model itself.

I run mine as plain Python scripts with a tool-calling model in the middle. No framework initially, then I moved two of them to LangGraph because I needed branching. I'll be specific about which ones later.

## Workflow 1: The research digest

**Goal:** take a list of 15-20 URLs (papers, docs, blog posts), extract the substantive claims, cluster them by theme, and produce a one-page brief with source links.

**Structure:**
1. Fetch tool reads each URL, strips HTML, returns text capped at 6,000 tokens per source.
2. Extract tool sends each document to the model with a fixed prompt: "List 3-5 concrete claims with supporting evidence. JSON only."
3. Cluster step: I pass all claim lists to the model with "Group these into 4-6 themes. Return theme name + claim IDs."
4. Synthesis step: model writes the brief, citing claim IDs which map back to URLs.
5. A final validation tool checks every cited claim ID exists. If not, loop back to synthesis with the error.

**Numbers:** 15 sources takes roughly 3-4 minutes end to end. Cost per run is around $0.30-$0.60 depending on document length. I run this twice a week.

**The honest part:** the clustering step is where it fails. Sometimes two themes overlap and the model splits a single idea across both. I catch this because I read the brief before sending it anywhere. I have not found a prompt that fully fixes it. I suspect the fix is a human-in-the-loop approval on themes, which I haven't built yet.

## Workflow 2: The codebase migration helper

**Goal:** move a small internal service from one framework to another. Not autonomous. It's a copilot loop.

**Structure:**
1. I point it at a directory. A file-walker tool returns the tree.
2. The agent reads one file at a time, proposes a translation, writes the new file to a `migrated/` folder.
3. A diff tool shows me the proposed change side by side.
4. I approve, reject, or give a correction. The agent logs my correction as a rule for subsequent files.
5. A test-runner tool executes the test suite after every approved file. If tests fail, the agent attempts one fix, then stops and surfaces the failure to me.

**Numbers:** a 40-file service migrates over about two evenings of my time, mostly spent reviewing diffs. Without the agent, the same work took me roughly five full days last time I did it manually. The speedup is real but it's review speed, not thinking speed.

**The tooling:** I use a local model for the file reading and a larger API model for the translation proposals. The split matters. Reading files with a big API model is wasteful and slow. Translating with a small local model produces worse code that I then have to rewrite.

## Workflow 3: Inbox triage and draft replies

**Goal:** process 40-80 emails a day into three buckets (urgent, needs reply, FYI) and draft replies for the second bucket.

**Structure:**
1. Gmail API tool fetches unread messages, metadata first, body only for messages that pass a subject/sender filter.
2. Classification step returns bucket + one-line reason.
3. For "needs reply," a drafting tool pulls thread history and generates a reply in my voice using 5 saved example replies as few-shot.
4. A safety check tool flags drafts that contain numbers, dates, commitments, or names I haven't mentioned. Those go to a review queue, never auto-send.
5. Drafts that pass the safety check are saved as Gmail drafts. I review and send.

**Numbers:** I spend about 20 minutes a day on email now instead of 90. The drafts are usable about 70% of the time; the rest need editing. The 30% edit rate is the honest cost. When the model misreads tone in a thread, the draft is subtly wrong and I have to catch it during review.

## The trade-off I want to be honest about

Agent loops accumulate error. A single bad tool result in step 3 propagates through steps 4 and 5, and by step 7 the output looks plausible but is wrong. I've learned to cap loop length aggressively: 8 iterations maximum, and a hard stop if the same tool is called twice with identical arguments. That single guardrail eliminated most of my runaway runs.

The second problem is evaluation. I can measure "did the brief get written" easily. I cannot measure "was the brief good" without reading it. Every workflow above has a human review gate somewhere. If you're building agents to remove humans entirely, I think you're building a liability. The value I get is removing the mechanical steps between decisions, not the decisions themselves.

## If you're starting

Pick one workflow that is boring, repetitive, and has a clear done condition. Write it as a straight script first, tools as plain functions. Add the loop only when the straight version is too dumb. Add a framework only when the loop gets complicated enough that you're tracking state by hand. That order saved me from building a lot of unnecessary machinery.

The code for all three is not shared publicly, but the structure above is enough to rebuild any of them in an afternoon. The hard part isn't the code. It's deciding which steps you trust the model to do and which ones you keep for yourself.
