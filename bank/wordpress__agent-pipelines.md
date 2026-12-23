# Agent pipelines

# How I Built a 6-Stage Agent Pipeline That Actually Ships Content

I spent four months running a single-agent content system before I admitted it wasn't working. One agent, one prompt, one shot at producing a finished post. The output was passable, sometimes, and I spent more time editing than I would have spent writing from scratch. So I broke the work into stages and put a different agent at each one.

This is what the pipeline looks like now. Six stages. Each agent has one job and one output contract. No agent sees the full brief. No agent improvises outside its scope.

## The Six Stages

**Stage 1 — Brief Agent.** Takes a topic string and outputs a structured brief: angle, audience, three key points, target word count, one required internal link. Output is a JSON object with fixed keys. If a key is missing, the pipeline stops here.

**Stage 2 — Research Agent.** Receives only the brief. Pulls supporting facts from a local knowledge base I built from 18 months of my own notes and archived articles. Returns five bullet points with source tags. No web search. The knowledge base is a simple SQLite file with FTS5 indexing. Fast, deterministic, no API calls.

**Stage 3 — Outline Agent.** Gets the brief plus the five research bullets. Produces a heading skeleton with one-line descriptions under each heading. Maximum 8 sections. This is the gatekeeper: if the outline exceeds 8 sections, the agent itself trims to the strongest 8 before passing downstream.

**Stage 4 — Draft Agent.** Writes from the outline. Gets no research bullets directly—only the outline's one-line descriptions. This forces the agent to stay on structure instead of dumping facts. Draft comes back at roughly 1.3x the target word count.

**Stage 5 — Edit Agent.** Cuts the draft to target length. Fixes transitions. Removes filler phrases. Returns a clean markdown file. This agent has the tightest prompt of all six—only 47 words of instructions. Tighter instructions meant more consistent output.

**Stage 6 — Format Agent.** Adds front matter, heading hierarchy checks, link validation, and a readability score. Outputs the final file ready for the CMS. If the readability score is below 60, it loops back to the Edit Agent with a note. Maximum two loops.

## What I Use to Run It

- **Orchestration:** A simple Python script, 312 lines. No framework. Each stage is a function that calls the API with a temperature of 0.3 for stages 1–3 and 0.7 for stage 4 only. Higher temperature on the draft stage gave me more varied sentence structure. Lower everywhere else kept the structure reliable.
- **Queue:** I use a flat file queue. Each job is a JSON line in a text file. A cron job picks up the next line every 90 seconds. I chose this over Redis because I can read the queue in any text editor when something breaks.
- **Storage:** Drafts land in a `/pending` folder. Approved files move to `/ready`. A nightly script pushes everything in `/ready` to the CMS via its REST API.
- **Cost:** Roughly $0.04 per finished post at current API pricing. I publish 12 posts per week. That's under $2.50 a month in API spend, plus hosting.

## The Trade-Off I Live With

The pipeline is rigid. If a topic doesn't fit the six-stage shape—say it needs a comparison table or a step-by-step tutorial with screenshots—the pipeline produces something usable but not great. I manually handle about 15% of topics outside the pipeline. I've tried adding a seventh "special format" stage and it collapsed into chaos because the branching logic made every other stage's output unpredictable. So I kept it at six and accepted the limitation. The 85% that flows through cleanly is worth the 15% I handle by hand.

## One Thing I Wish I'd Known Earlier

Stage 2 (Research) was the hardest to get right. My first version let the research agent search the web freely. Output was inconsistent, citations were wrong, and I spent hours fact-checking. Switching to a closed knowledge base eliminated that problem entirely. The limitation is real: I can only write about things I've already documented. But the reliability gain was enormous, and I'd rather have a smaller, accurate knowledge base than a large, noisy one.

If you're building something similar, start with fewer stages than you think you need. I started with three and added stages only when a specific failure pattern repeated at least ten times. Premature complexity in agent pipelines is worse than no pipeline at all.
