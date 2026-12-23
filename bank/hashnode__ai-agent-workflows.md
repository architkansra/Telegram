# AI agent workflows

**AI Agent Workflows That Actually Hold Up**

When I first started stitching together autonomous agents, I thought the hardest part would be getting the model to talk to itself. What I learned is that the real work is in the gaps between prompts—the way context accumulates, how failures cascade, and where you draw the line between "automated" and "hand-held."

Below is the workflow I actually use, built from repeatable patterns rather than hype. It’s not a magic loop; it’s a disciplined structure that keeps agents useful without turning into a debugging nightmare.

### The Four-Phase Pattern I Rely On

Every workflow I build follows the same skeleton. The names of the functions or services may change, but the shape stays the same.

1. **Define the objective in a single sentence**  
   Before any code runs, I write the goal as if I’m briefing a new hire. No abstractions, no “optimize everything.” Just one clear outcome. Example: “Generate a 300-word summary of this research PDF and export it as Markdown.”

2. **Plan the tool chain**  
   I map out exactly which operations need to happen, in order. Usually this looks like:  
   - Parse input (PDF → text)  
   - Pass a cleaned prompt to the model  
   - Extract structured data from the response  
   - Write the output file  
   I keep this as a simple list or a directed graph on a whiteboard. If I can’t draw it without a fancy tool, it’s too complex to automate reliably.

3. **Execute with bounded loops**  
   Instead of “run until done,” I set a hard limit on iterations (usually 3–5) and a clear success condition. If the agent hits the limit, it stops and returns a status flag + partial results. This keeps the system from looping endlessly on a vague prompt.

4. **Validate and hand off**  
   The final step isn’t “done.” It’s a quick validation pass—either a regex check, a length guard, or a human review flag. If it passes, the output moves to the next stage (email, database, dashboard). If not, the workflow logs the failure and stops.

### Concrete Tools I’ve Found Stable

I don’t chase every new framework. My go-to stack has been stable for years and keeps the code readable:

- **Python** for the orchestration glue (no heavy dependencies, easy to debug)
- **OpenAI function calling** (or any LLM that supports structured output) to turn model responses into executable data
- **JSON Schema** for defining what the agent is allowed to produce—this is the single most effective guardrail I’ve added
- A tiny custom loop script that reads the schema, calls the model, checks the output against the schema, and either proceeds or exits with a reason

Here’s a stripped-down example of the loop I run (language-agnostic in spirit, but written in Python for reproducibility):

```python
MAX_ITER = 3
for i in range(MAX_ITER):
    response = model.call(system_prompt + user_prompt)
    if schema.validate(response):
        write_output(response)
        break
    else:
        user_prompt = f"Previous attempt failed validation. Try again. Attempt {i+1}/{MAX_ITER}"
else:
    log_failure("Schema validation failed after maximum iterations")
```

The `schema.validate()` call is where most of the reliability comes from. I define the expected keys, types, and constraints upfront, and the model learns to respect that boundary.

### One Honest Trade-Off

The trade-off I’ve accepted is **complexity vs. flexibility**. The more I constrain the workflow—strict schemas, hard iteration limits, explicit validation—the more
