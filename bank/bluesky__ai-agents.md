# AI agents

# I Stopped Calling Them "Agents"

I built workflows where a model picked its own tools, chained its own steps, and reported back. LangChain at first, then a custom loop, then function-calling. The demos always looked magical. Production never matched.

What actually worked: I stopped letting the model decide the sequence. One job at a time, a strict JSON schema for the output, and a retry count of 3 with the error fed back into the prompt. Success rate went from roughly 60% to 94% on the same tasks. Latency dropped too — from 45 seconds average to about 8 seconds, because planning loops stopped burning tokens.

The tools I kept: a web fetcher with a 10-second timeout and a 4KB response cap, a calculator, and a file writer. That's it. Every tool that did "two things" got split into two tools. The model picks wrong less when the choice is obvious.

The trade-off I accepted: this is barely an agent anymore. It's a pipeline with a language model at each node. I gave up the elegance of "it figures it out" for reliability. If a use case truly needs autonomous planning — open-ended research, novel problem solving — expect more retries, more cost, and more surprises. For most business tasks, the pipeline wins.

Autonomy and reliability pull in opposite directions. Most production systems I've worked on land closer to the pipeline end than the demo suggests.
