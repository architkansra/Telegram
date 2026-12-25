# AI agent workflows

# The AI Agent Workflow I Actually Use to Ship Weekly Content

I spent three months building a content pipeline that runs on AI agents, and most of it was a waste until I stopped treating the agent like a chatbot and started treating it like a junior employee with a checklist. Here is the workflow that stuck.

## What I'm Running

A three-agent chain built on Claude Code and a small Python script. Total setup time was about six hours. Total ongoing maintenance is under fifteen minutes a week.

The pipeline takes a keyword brief and produces a draft blog post plus a social post, with a human review gate in the middle. I use it for a niche tech blog that publishes twice a week. Before this, each post took me four to six hours. Now it takes about ninety minutes, most of which is my own editing.

## The Three Agents

**Agent 1 — Researcher.** Input is a keyword and a target audience. It searches the web, pulls the top five results, extracts the outline patterns, and writes a one-page brief: recommended title, H2 structure, three facts worth including, and the gaps competitors miss. I give it a strict word budget of 400 words for the brief. Anything longer and it starts hallucinating.

**Agent 2 — Drafter.** Input is the brief plus a style guide file I keep in a folder. The style guide is 200 lines of rules: sentence length limits, banned phrases, voice notes, example paragraphs. The drafter writes the full post. I cap output at 1200 words.

**Agent 3 — Red-teamer.** Input is the draft. It looks for factual claims without support, vague statements, and anything that sounds like AI filler. It returns a numbered list of problems. I do not auto-fix these. I read them and edit by hand.

## The Glue

A 140-line Python script orchestrates the three calls in sequence, writes intermediate files to a `runs/` folder, and stops if any agent returns an empty response. That stop condition has saved me twice when an API call silently failed.

The style guide lives as a plain text file and gets injected into the drafter's system prompt. Changing my voice means editing that file, not retraining anything.

## The Honest Limitation

The red-teamer is wrong about thirty percent of the time. It flags real-but-minor issues as critical and misses actual hallucinations when they are buried in long paragraphs. I cannot trust it to auto-approve anything. It is a second pair of eyes, not a safety net.

Also, the researcher's web search is brittle. If the top results are paywalled, the brief degrades. I have not solved this. I just re-run with a different keyword when it happens.

## What I Would Tell Someone Starting

Build one agent first. Get it working end to end before adding the second. I tried to build all three at once and spent a week debugging interactions that were really just bad prompts in agent one.

Keep every intermediate output as a file. When something breaks, you want to know which agent broke, not which line in a chain failed.

And write the style guide before you write the code. The style guide is the product. The agents are just the factory.
