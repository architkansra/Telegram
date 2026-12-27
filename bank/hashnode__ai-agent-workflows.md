# AI agent workflows

# Building Reliable AI Agent Workflows That Last

I’ve spent years stitching together agent loops that actually finish a job instead of looping forever. What I’m about to share isn’t theory pulled from a research paper—it’s the practical sequence I use when I need an LLM to do more than just chat, and actually get something done.

### The Core Loop: Think → Act → Observe → Decide

Every stable agent workflow I’ve built rests on four repeatable steps. I don’t fancy them up with fancy names; I just make sure each stage has a clear input, a defined output, and a hard stop if things go off the rails.

1. **Think** – The model reads the user request, extracts the intent, and decides which tool (if any) to use. I almost always give it a tiny JSON schema to steer the output. That alone cuts downstream parsing time by roughly half.
2. **Act** – The selected tool runs. I make sure every tool returns plain text or a minimal JSON blob. If a tool spits out HTML or large binary data, the next step usually breaks, and I’ve learned to filter that at the door.
3. **Observe** – The result comes back. I feed it back into the prompt exactly as-is, no summarization unless I’ve pre-built a summarizer. The model needs to see the raw failure or success to make a smart next call.
4. **Decide** – The model checks: Did we hit the goal? Is there an error? Should we loop again? If the loop count hits a ceiling I set (usually 3 or 4, never more), the agent stops and returns a summary of what was attempted.

### Tools That Stay Put

I keep the toolset deliberately small and interchangeable. Over the years I’ve settled on a few that don’t require me to chase API changes every few months:

- **Function calling** via the major LLM providers (the feature’s been stable long enough that I don’t need to name-drop versions).
- **Simple HTTP endpoints** that return JSON. I write them once and reuse the contract across projects.
- **Local scripts** for things like file manipulation or data transformation. Running things locally keeps the cost per run near zero, and I can add retries or logging without worrying about rate limits.

If you’re just starting, I’d recommend picking one provider’s function-calling mode and building a “hello world” loop before adding more tools. Each additional tool is a new failure point, and I’ve seen projects collapse under the weight of over-engineered chains.

### One Honest Trade-Off

The main limitation I’ve hit is that longer chains start to drift. I’ve run workflows where the agent loops 6+ times, and by the end, the model’s interpretation of the original goal has warped enough that the output is barely recognizable. To counter this, I cap iterations at a fixed number and add a manual check-point after the third loop. It means a human has to glance at the intermediate results, but it saves hours of debugging downstream. The trade-off is clear: a slightly shorter automated path in exchange for predictable, usable output.

### A Minimal, Ready-to-Run Skeleton

If you want to copy something today and tweak it later, here’s the smallest working pattern I’ve found. It uses function calling, a single tool, and a hard-coded iteration limit.

```python
# Pseudo-code, provider-agnostic
max_loops = 3
for i in range(max_loops):
    response = model.generate(system_prompt + "\nUser: " + user_query + "\nLoop: " + str(i))
    tool_call = parse_json(response.tool_output)
    if not tool_call:
        break
    result = run_tool(tool_call)
    user_query = user_query
