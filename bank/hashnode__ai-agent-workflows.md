# AI agent workflows

# AI Agent Workflows: A Practitioner's Blueprint

I first built an agent workflow because I needed to automate a repetitive research task that would otherwise eat up several hours each week. What started as a curiosity project became a reliable part of my daily toolkit. In this post, I’ll walk through the actual structure I use, the tools that showed up most often, and the one trade-off I’ve learned to live with.

### What an agent workflow actually is
At its core, an agent workflow is a loop: the model decides what to do, executes an action, observes the result, and repeats until the goal is met or a stop condition is hit. I’ve found this structure works best when each step is explicit and the “decision point” is left to the model rather than hard-coded.

### The actual steps I follow
1. **Define the outcome** – I write a one-sentence goal the agent can measure. Instead of “analyze market trends,” I’d phrase it “list the top three competitors by revenue for the given quarter.”
2. **Set up the toolset** – I keep it minimal. A Python environment, an OpenAI API key, a simple vector store for memory, and a task queue (I use `rq` or `celery` for anything longer than a single run). Each tool has a single responsibility; the model never has to guess which one to reach for.
3. **Write the loop** – The agent calls a function, gets a result, and either finishes or asks for another action. I cap the loop at five iterations. Beyond that, I step in manually rather than letting the model spin.
4. **Add memory (sparingly)** – If the task spans multiple runs, I store the last three outputs in a small SQLite table. This keeps the context window from filling up and prevents the agent from repeating itself.
5. **Test, capture, repeat** – I run the workflow once manually, inspect the logs, and adjust the prompt or tool boundaries before automating.

### Concrete numbers and tools that have stuck
- **Model**: `gpt-4o-mini` for most classification and generation tasks; `gpt-4o` when the task requires multi-step reasoning.
- **Cost**: A full run (including embedding lookups and three loop iterations) averages around `$0.08` in my setup. If I increase the iteration cap to seven, the cost roughly doubles.
- **Codebase**: Roughly 180 lines of Python glue code, plus prompts stored as `.txt` files so I can version-control them alongside the logic.
- **Environment**: Runs on my local machine or a cheap `t3.small` EC2 instance. I’ve never found a need for a dedicated orchestration platform like LangChain or CrewAI for the types of tasks I handle.

### The honest limitation I’ve accepted
The biggest trade-off is state management. Agents are stateless by design, and every time I add memory—whether it’s a vector DB, a JSON file, or a database row—I’m adding latency and cost. I’ve also seen agents drift off track when the prompt isn’t tightly scoped; a five-line system prompt works better than a paragraph of “rules” that the model ignores or interprets differently halfway through a run. I accept that some tasks just aren’t a good fit for autonomous execution, and I keep a manual fallback ready.

If you’re just starting out, I’d recommend picking one repetitive task, wiring a single API call to a model, and looping it twice. From there, the structure reveals itself naturally, and the tools you actually need will show up before you go hunting for them.
