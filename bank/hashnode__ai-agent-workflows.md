# AI agent workflows

# How I Chain AI Agents Into a Reliable Content Pipeline (Without the Chaos)

I spent three months watching single-prompt AI calls fail me before I stopped treating agents like magic boxes and started treating them like junior freelancers with a checklist. That shift cut my editing time by roughly 70% and turned a process that used to lose me hours into something I can run in under 40 minutes per piece.

Here's the workflow I actually use.

## The Problem With One Giant Prompt

My early approach was simple: dump a brief, a tone guide, and a word count into one prompt, then hope for a publishable draft. It worked maybe one in four times. The other three attempts needed so much rewriting that I would have been faster typing from scratch.

The issue wasn't the model. It was asking one agent to research, outline, write, fact-check, and format in a single breath. Each of those is a different cognitive task with different failure modes. When they all happen at once, errors compound silently.

## The Pipeline I Replaced It With

I split the work into five sequential agents, each with one job:

**1. Researcher.** This agent gets the topic and a list of source URLs. Its only output is a structured bullet list of facts, statistics, and quotes, each tagged with its source. I cap it at 20 bullets. If it can't find enough, it says so instead of inventing.

**2. Outliner.** Takes the research bullets and produces a heading structure with one-sentence summaries under each. I force it to include a "counterargument or limitation" section because otherwise every piece reads like a brochure.

**3. Writer.** Gets the outline and research, writes section by section. I pass the tone guide as a separate system message here, not as part of the outline, because mixing them caused the tone instructions to get diluted.

**4. Fact-checker.** Takes the draft and the original research bullets. Its job is narrow: flag any claim in the draft that doesn't trace back to a bullet. It returns a list of flagged sentences with suggested fixes. It cannot add new content.

**5. Polisher.** Fixes grammar, tightens sentences, checks formatting consistency. This is the only agent that touches the final draft without a specific checklist.

## The Orchestration Layer

I run this with a simple Python script using the OpenAI API, not a fancy framework. Each agent is a function that takes a string and returns a string. Total code is around 180 lines. I tried LangChain for two weeks and abandoned it because the abstractions hid the exact prompt being sent, which made debugging impossible.

The script writes each agent's output to a markdown file in a `pipeline/` folder. If step 4 flags more than five issues, I stop and send it back to the writer with the flags attached. This happens roughly 30% of the time.

## Numbers From the Last 50 Pieces

- Average pipeline runtime: 6 minutes per piece
- Manual editing after pipeline: 12 minutes average
- Pieces needing full rewrite: 2 out of 50
- Pieces published without human edits: 0 (I always read them, but 14 needed only typo-level fixes)

## The One Trade-Off I Haven't Solved

The fact-checker agent is my weakest link. It catches invented statistics well but misses subtle distortions where a real number gets attached to the wrong claim. I caught one instance where a "40% improvement" figure from a case study got applied to a different use case entirely. The fact-checker passed it because the number was real and the source was real; the pairing was wrong.

My current mitigation is manual spot-checking of every statistic, which adds about 4 minutes per piece. I'm testing a sixth agent that specifically verifies claim-source pairing, but so far it's only caught 60% of the errors I can find manually. I'm not sure whether to keep investing in that or just accept the manual check as permanent overhead.

## What I'd Tell Someone Starting Out

Don't build five agents on day one. Start with two: a writer and a separate editor. Get that loop stable, then split the editor into fact-checker and polisher. Add research as a separate step only when you notice your writer hallucinating sources. Each split should respond to a specific failure you've observed, not to an architecture diagram you found online.
