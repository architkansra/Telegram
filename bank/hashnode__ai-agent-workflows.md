# AI agent workflows

# AI Agent Workflows

I first built an AI agent workflow around five years ago, trying to automate a repetitive data-gathering task. What started as a simple script calling an LPM API quickly turned into a multi-step system with planning, tool use, and result synthesis. Over time, I've settled on a pattern that feels repeatable without requiring a full engineering team every time I need something new.

The core structure I use follows four stages: define the objective, plan the steps, execute with tools, and evaluate the output. I keep the objective stage extremely tight—a single sentence describing what success looks like. If the prompt is vague, the agent tends to drift, so I spend time framing it concretely before anything else.

For planning, I use a simple loop: the agent writes a short step-by-step plan, then checks it against a mental model of available tools. I don't automate the planning itself; I just give the agent a template and let it fill in the blanks. This keeps the system predictable and makes debugging much easier when something goes wrong.

Execution is where most of the time goes. I wire the agent to specific tools—usually a search API, a calculator, and a file-reader. In my experience, a well-scoped tool call takes about 600 to 900 milliseconds, but that jumps to two or three seconds if the context window grows beyond a few thousand tokens. I keep the context tight by summarizing prior turns and truncating irrelevant details. Memory is stored as a lightweight JSON log outside the model's context, which I find cheaper and more reliable than forcing everything into the prompt.

Evaluation comes after each cycle. I check whether the output matches the original objective, and if it doesn't, I either retry with a adjusted prompt or surface the error for manual review. I've found that setting a hard limit on retries—three attempts max—prevents infinite loops and keeps the system from eating up credits needlessly.

One honest limitation I've hit: stateful workflows, especially those requiring memory of earlier decisions, get messy fast. The model doesn't naturally persist state across calls, and stitching together a reliable history requires extra code or a separate database. I've accepted that some tasks just aren't a good fit for a fully autonomous agent, and I'll often fall back to a hybrid approach where a human steps in at a decision point.

If you're just starting out, I'd recommend sketching the four stages on paper first, then prototyping one stage at a time. Don't try to build the whole loop in a single sprint—get the execution step working, then add planning, then evaluation. The workflow becomes much more maintainable when each piece can be tested independently.
