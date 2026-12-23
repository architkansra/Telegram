# AI agents

# AI Agents: What Actually Works in Production

I've spent the past year moving AI agents from demo to production, and most of the advice online is wrong about one thing: agents don't fail because the model is dumb. They fail because the tool boundary is sloppy.

Here's the setup that's held up for me across three different products.

**Start with one tool, not ten.** Every agent I've built that tries to start with a full tool belt hallucinates tool selection within the first ten turns. Pick the single highest-value action — say, a database lookup or a code execution call — and make it bulletproof. I measure success as "did the agent call the right tool with valid arguments" on 50 hand-labeled traces. Below 90%, I don't add a second tool. Period.

**Write the tool description like a spec, not a summary.** The biggest lever I've found is the description field. "Search the web" gives you garbage. "Search the web for factual, time-sensitive information when the user's question requires data newer than the model's training cutoff" cuts hallucinated calls roughly in half. Include argument constraints, return shape, and when *not* to call it.

**Add a verification step as a separate agent.** I run a cheap fast model as a critic after every tool call. Its only job: "did the tool result actually answer the question, or should we try again?" This costs about 30% more tokens and has saved me from cascading failures more times than I can count.

**Cap iterations hard.** Max 5 tool calls per user turn, hard stop. Agents loop. They will always loop if you let them.

**The honest limitation:** even with all of this, agents degrade sharply on tasks requiring more than 3 sequential tool calls. The error compounds. For those workflows, I stop calling it an agent and write a deterministic pipeline with the LLM handling one decision point at a time. Less impressive in a demo. More reliable in production.

That trade-off — autonomy vs. reliability — is the real decision, and it's worth making on purpose rather than by default.
