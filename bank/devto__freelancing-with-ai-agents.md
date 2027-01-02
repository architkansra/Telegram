# Freelancing with AI agents

# I Run a Solo Freelance Practice With Three AI Agents. Here's the Stack and the Real Math.

I'm a solo freelance developer. Three AI agents now carry roughly half of my billable work. My hours per week dropped from about forty-five to about twenty-eight, revenue stayed flat, and my stress did not. That last part is the honest bit, and I'll get to it.

This is the setup I actually use, the numbers behind it, and the one limitation that almost made me quit the whole thing.

## What counts as an "agent" here (and what doesn't)

I draw a hard line. A code-completion tool that finishes my line while I type is not an agent. An agent, in my workflow, is a program that takes a goal, uses tools in a loop, and produces an artifact I review before it ships. Three things have to be true:

1. It reads real context (repo, issue, tests), not just my prompt.
2. It acts in a loop (call tool, observe, decide next step).
3. Its output is a draft I approve, not a final answer.

If a tool doesn't meet all three, it's a productivity aid, not an agent. I have plenty of those too. They're just not in this post.

## Agent 1: the scoping agent

This one has the highest leverage and the lowest risk, so it's where I'd tell anyone to start.

It's a small Python script built on the Anthropic API with tool use. It takes a client repo URL and an issue description. Its tools: list the file tree, read a file, search the codebase, run the existing test suite, open a draft PR with a spec. It loops until it has enough context, then writes a markdown spec with acceptance criteria, affected files, and a rough estimate.

On a typical ticket, scoping used to take me two hours of reading. Now it takes about fifteen minutes of review. The agent is wrong about estimates maybe one in four times, but the spec itself is usually solid, and the estimate is just a starting point for my
