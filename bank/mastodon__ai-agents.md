# AI agents

# What AI Agents Actually Do Well (and Where They Fall Apart)

I run a small content pipeline where a single agent takes a topic, drafts an outline, fetches three source URLs, and produces a first draft. It works about 80% of the time. The other 20% is where the useful lessons live.

The setup is deliberately boring: one agent, four tools — web fetch, a search API, a markdown writer, and a fact-check prompt. I tried a three-agent orchestration framework first and it burned tokens coordinating between agents while hallucinating handoffs. One agent with good tools beat it in every metric I tracked.

Steps that actually moved the needle:

1. Tight scope beats broad mandate. "Write a 600-word post on X" outperforms "write about X" by a wide margin.
2. Cap tool calls at 5 per run. Past that, the agent starts looping and re-fetching the same URL.
3. Force a self-audit before output: "List three claims in this draft that might be wrong." This catches roughly 60% of hallucinations in my testing.
4. Store every run's tool log. I keep the last 500 runs in SQLite. When output is bad, I diff the tool calls instead of guessing.

Where agents break: they assemble well and judge poorly. Mine will fetch a source, misread a sentence, and cite it with total confidence. I still review every draft. Skip review and you'll publish something false before you notice.

Cost in my setup: roughly $0.12 per run on a small model with prompt caching. At 10 runs a day that lands near $36 for 300 runs. Cheaper than my coffee habit, but only because I kept the agent count at one.

If you're starting: one agent, three tools, a hard step limit. Add complexity only when the simple version fails on a specific, measurable task.

#AIagents #automation
