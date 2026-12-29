# AI agent workflows

# AI Agent Workflows That Stay Useful Over Time

I first built an automated research assistant about four years ago. The goal was simple: take a topic, fetch three credible sources, summarize each in two sentences, and output a one-paragraph brief. What I thought would take a weekend turned into months of tweaking loops, debugging tool calls, and figuring out how to keep the whole thing from drifting off the rails.

What I learned applies no matter which model you’re running or which framework you prefer. Here’s the workflow that actually held up, the concrete steps I use, and the one trade-off I’ve learned to live with.

### The Four-Part Loop That Works

Every reliable agent I’ve built circles through these four phases. They’re not tied to a specific SDK or version—they’re patterns.

1. **Goal decomposition**  
   I start by asking the model to break the user’s request into discrete, executable steps. Instead of “write a report on solar adoption,” I’ll get back something like “find 2023 data on residential solar installations in Germany, summarize cost trends, list three policy incentives.” This step costs almost nothing in tokens and prevents the agent from trying to do everything in one shot.

2. **Tool selection & schema preparation**  
   Each step from phase 1 gets mapped to a tool. I keep the schemas flat: a name, a description, and a JSON parameter list. No nested objects, no dynamic generation that changes between runs. If the agent can’t describe the tool call in plain language, I don’t use it.

3. **Execution with guards**  
   I run the tool, capture the output, and feed it back into the model with a strict “keep it concise” instruction. I always set a max iteration count—usually 5. After that, the agent stops and returns what it has. This isn’t about being mean; it’s about preventing runaway loops that eat credits and time.

4. **Reflection & cleanup**  
   Before returning to the user, the agent checks its own work. Does the output match the original request? Are there any missing pieces? I use a very short prompt: “In one sentence, state what was accomplished and what, if anything, is missing.” If something’s off, I loop back once. More than that and the quality tanks.

### Concrete Numbers I Use

- **Token budget:** I keep the entire prompt (system + user + tool outputs) under 2,000 tokens. Most capable models handle this comfortably, and it forces me to write tighter prompts.
- **Loop limit:** 5 iterations maximum. I’ve seen agents that “try harder” after hitting the limit and just generate noise.
- **Tool calls per run:** Usually 1 to 3. If a step requires more, I split it into its own sub-workflow.

### The One Honest Trade-Off

The more steps you add to an agent workflow—the reflection, the validation, the retry logic—the better the output quality, but the cost per run climbs linearly. I’ve had agents that cost $0.03 per task become $0.12 because I added a second reflection pass and a fallback tool. I accept that some tasks will be “good enough” on the first pass, and I design the workflow to fail fast and cheap rather than perfect and expensive.

If you’re just starting out, I’d recommend building the four-phase loop above, capping loops at 5, and keeping the prompt under 2,000 tokens. From there, add one reflection step, measure the cost, and decide if the improvement is worth the trade-off. The workflow stays useful because it’s not built on what’s new—it’s built on what actually runs.
