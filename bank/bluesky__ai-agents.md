# AI agents

# How I Actually Use AI Agents in My Workflow

I spent three months building an agent that books meetings for me. It took 47 hours of debugging and saves me about 6 hours a week. Here's what actually works.

**What an agent is (plainly):** a loop. The model reads a task, picks a tool, runs it, reads the result, and repeats until done. That's it. No magic.

**My stack:**
- Python 3.11, LangGraph for the loop
- Claude as the reasoning model
- Calendly API + Gmail API as tools
- A PostgreSQL table holding conversation state

**The loop I run:**
1. Receive an inbound email request
2. Agent calls `check_availability` (reads my calendar)
3. Agent proposes 3 time slots
4. Agent drafts the reply email
5. Human (me) clicks send — I kept this gate on purpose

**Three things I learned the hard way:**
- Give agents a budget: max 8 tool calls per task. Without it, mine once looped 40 times trying to parse a malformed JSON response.
- Log every tool call to a file. When it fails (and it will), you need the trace.
- Start with one tool. I launched with five and spent two weeks debugging which one was broken.

**The honest trade-off:** my agent is slower than me at booking a single meeting. It earns its keep only on volume — roughly 12+ bookings a week. Below that, the maintenance cost outweighs the savings.

If you're starting: build the dumbest possible version first. Mine v1 was a 60-line script with no memory. It worked, and it taught me what to actually automate.
