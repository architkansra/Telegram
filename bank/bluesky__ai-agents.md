# AI agents

# The 3-question filter I run before giving an agent a task

I've been running small AI agents on repeatable workflows for a while now, and the biggest mistake I made early was handing them open-ended jobs. "Research this topic." "Plan my week." Vague prompts, vague results, lots of cleanup.

So now every task has to pass three questions before I let an agent touch it.

1. Is the output checkable in under 30 seconds? If I can't verify the result fast, the agent is doing judgment work I haven't defined. Bad fit.
2. Does it have a clear done-state? "Summarize these 12 support tickets into a bullet list of bugs, one line each" — done-state is obvious. "Make the docs better" is not.
3. What's the blast radius if it's wrong? Drafting an internal Slack summary? Low. Sending an email to a customer? High. I keep agents on the low-blast-radius side of that line and review anything that leaves the house.

The trade-off: this filter kills a lot of the "magic" use cases people post about. My agents do boring, verifiable work. But boring verifiable work is what actually compounds. The flashy stuff just compiles into cleanup hours.

One thing I still get wrong: I'll relax question 1 for a task I'm excited about, then spend 20 minutes fixing output that looked 90% right. The 10% that's wrong is where all the time goes.

Tools I use: a simple loop that fetches, transforms, writes to a file, and stops. No open-ended autonomy.
