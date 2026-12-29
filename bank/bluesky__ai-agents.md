# AI agents

# How I Actually Use AI Agents (And Where They Break)

I spent about three months last year trying to make an AI agent do my weekly research digest. The promise was simple: give it a topic, let it browse, summarize, and hand me a clean brief. The reality was messier, and the mess taught me more than the successes.

Here's what actually worked.

I settled on a narrow scope: one agent, one job. Instead of a general-purpose "do everything" agent, I built a small pipeline using the Anthropic API with tool use — search, fetch URL, write to a markdown file. Three tools, strict JSON schema, explicit stop conditions. The agent had a hard cap of 12 tool calls per run and a 60-second timeout. Those two limits alone cut my failed runs by roughly half.

The prompt structure mattered more than the model. I gave the agent a role, a checklist of steps, and a definition of "done." Something like: search 3 sources, fetch at least 2, produce a 400-word summary with 3 citations, then stop. Without the stop condition, it would happily loop — searching, re-searching, rephrasing the same query until the token bill made me wince.

I also added a verification step that cost almost nothing: a second cheaper model call that simply asked "does this summary contain claims not supported by the fetched sources?" That caught the most common failure — confident-sounding fabrications stitched between real facts. Not all of them. But enough.

Where it broke: context drift on long tasks. Once a run exceeded about 8 tool calls, the agent started forgetting its original instructions and riffing. I tried fixing it with longer system prompts and it got worse, not better. What actually helped was truncating old tool results to one-line summaries after they were used, keeping the working context under ~4,000 tokens of "active" material.

The honest trade-off: agents are great at breadth and terrible at judgment. Mine saves me about 90 minutes a week on research collection. It cannot tell me which of three conflicting sources is right. That part is still mine, and I've stopped expecting the agent to handle it.

If you're starting out, pick one repetitive task with a clear success condition, cap the tool calls, and add a verification pass. Skip the multi-agent frameworks until you've felt a single agent fail ten times — the failure modes are educational.
