# Agent pipelines

# How I Build Agent Pipelines That Actually Ship

I spent three months watching single agents fail at tasks that looked trivial on paper. The fix wasn't a better model. It was splitting the work into a pipeline of small, opinionated agents that hand off clean artifacts to each other. This is the exact setup I run for everything from research briefs to invoice processing.

## What a Pipeline Actually Is

A single agent tries to plan, gather, reason, and format in one pass. It forgets half of what it gathered by the time it writes. A pipeline breaks that into stages, each with one job and one output schema. Stage one finds sources. Stage two extracts facts. Stage three writes. Each stage gets a fresh context window with only what it needs.

The rule I follow: no stage should need more than 2,000 tokens of input to do its job. If it does, I split it again.

## The Five Stages I Always Use

**1. Intake.** A tiny agent parses the request into a structured job object. Fields: goal, audience, constraints, deliverable type. I use a JSON schema with `required` on every field. If parsing fails, the job bounces back with a clarifying question instead of guessing.

**2. Research.** This agent gets the job object and a search tool. It returns a list of 5 to 8 sources, each with a URL, a one-sentence summary, and a relevance score from 1 to 5. It is forbidden from writing prose. Pure extraction.

**3. Fact check.** A second agent takes those sources, opens each one, and pulls 3 to 5 verifiable claims per source. Claims must include the exact quote or data point. If a source contradicts another, both claims are flagged with a conflict note. This stage is the one I almost skipped early on, and it's the one that saved me from publishing garbage twice.

**4. Draft.** Only now does a writing agent touch the content. It receives the job object plus the verified claims list. It never sees raw search results. Drafting takes 8 to 15 seconds for a 1,200-word post.

**5. Review.** A final agent checks the draft against the job object and a checklist: keyword presence, tone match, no unsupported claims, reading level. It returns either `PASS` with a score, or a list of specific fixes. If it fails twice, the job goes to a human queue.

## The Tools and Numbers

I run the whole thing on a single VPS with 4 vCPUs and 8GB RAM. The orchestrator is a 200-line Python script using LangChain's LCEL for wiring. Each stage is a separate prompt file in a `/prompts` folder, versioned in git. Costs average $0.03 to $0.07 per completed job depending on research depth. A typical job finishes in 45 to 90 seconds end to end.

For tracing, I pipe every stage's input, output, and token count into SQLite. When something drifts, I can replay stage three on its own with the exact same input and see where it broke. That debugging loop is worth more than any framework feature.

## The One Trade-Off I Accept

Pipelines are slower to iterate than single agents. Changing one prompt means re-running the full chain to see the downstream effect, and a full run costs about 60 seconds. I tried parallelizing stages 2 and 3, but the fact checker needs the researcher's source list, so they're sequential by nature. If you need sub-second responses, this architecture is the wrong tool. For anything where quality beats speed, the trade-off pays for itself by the third published piece.

## Closing Thought

The biggest mistake I made was optimizing prompts before fixing the handoffs. Once the artifacts between stages had strict schemas, the prompts became simple and the failures became rare. Build the contracts first, then tune the words.
