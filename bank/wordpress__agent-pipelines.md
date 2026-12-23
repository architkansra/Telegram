# Agent pipelines

# I Built a 4-Agent Pipeline That Writes Drafts While I Sleep

I spent three weeks last quarter rebuilding my content workflow from scratch. Not because I wanted to, but because I was spending eleven hours a week on tasks that felt mechanical: researching topics, outlining, drafting, then editing. The research and outlining parts were the real time sinks. I kept thinking there had to be a way to automate the pipeline without handing everything to a single model and hoping for the best.

The problem with single-prompt content generation is that one model doing everything produces flat, generic output. I tried it. The draft would read fine for the first three paragraphs, then drift into vague generalities. No specific numbers, no real structure, no point of view. It was obvious to any reader that a machine wrote it.

So I split the work into four agents, each with a narrow job and a handoff format. Here is the pipeline I use now.

## The Four Agents

**Agent 1: Researcher.** This one takes a topic and a target keyword, then pulls together a structured brief. I give it access to three sources: my own notes folder (about 200 saved articles and past drafts), a search tool, and a competitor scan that checks the top five results for the target keyword. Its output is a single JSON file with five fields: key claims, supporting stats, counterarguments, gaps in competitor coverage, and a list of three angles that none of the competitors are using. That last field is the gold. The whole run takes about forty seconds and costs roughly twelve cents in API tokens.

**Agent 2: Outliner.** This agent receives the JSON brief and produces a detailed outline. Not a vague skeleton with bullet points like "Introduction" and "Conclusion." A real outline with section headers, three to five sub-points per section, suggested word counts, and a notes field indicating which stats or claims from the brief should appear where. I built this as a system prompt with a strict output template. It takes about twenty seconds and costs four cents.

**Agent 3: Drafter.** This is the most expensive agent. It takes the outline and writes a full draft in my voice. I had to feed it twelve of my published articles as style examples before it started producing sentences that sounded like me. Even now, it still overuses em dashes and sometimes opens paragraphs with "When it comes to," which I delete in editing. But the structural quality is dramatically better than single-prompt output because it is working from a detailed outline instead of improvising. A typical draft runs 1,200 to 1,800 words and costs between thirty and fifty cents depending on outline complexity.

**Agent 4: Editor.** This one is different from the others. Instead of generating, it critiques. It receives the draft and runs five checks: factual consistency against the brief, tone match against my style samples, paragraph length variance (I want mix of short and long paragraphs), banned phrase detection (I keep a list of forty-seven phrases I never want in my writing), and a redundancy scan that flags sentences repeating ideas already stated. It outputs a list of specific line-level edits. It does not rewrite. I do the rewrites myself based on its notes.

## How They Connect

I use a simple Python script that chains them together. Agent 1 writes to a file. Agent 2 reads that file and writes to another. Agent 3 reads the outline file. Agent 4 reads the draft. Each step has a retry loop: if the output fails a schema validation check (missing a required field, wrong format), it retries up to three times with a modified prompt that includes the validation error. After three failures, it stops and alerts me.

The total cost per article is under eighty cents in API fees. The total runtime is about ninety seconds. I review and edit for twenty to thirty minutes per piece. My previous manual process took four to five hours per article.

## The Trade-Off I Accepted

Here is the honest limitation. The pipeline produces strong first drafts, but it cannot produce a first draft I would publish without editing. The Editor agent catches structural problems well, but it misses nuance. It will not tell me that a paragraph feels emotionally flat, or that a transition is technically smooth but logically abrupt. It cannot judge whether a story lands. Those calls still require a human sitting with the text, reading it aloud, feeling the rhythm.

I also noticed that the pipeline struggles with topics outside my established niche. When I tested it on a completely unfamiliar subject, the Researcher agent hallucinated two statistics that sounded plausible but did not exist. I caught them in editing, but it reinforced that the pipeline is a tool for acceleration, not replacement.

## What I Would Change

If I were starting over, I would add a fifth agent between Drafter and Editor: a fact-checker that verifies every claim and statistic against a live search. That would add maybe twenty seconds and ten cents per run, but it would eliminate the hallucination risk that still makes me nervous. I have not built it yet because the current pipeline already saves me enough time that the marginal improvement feels small. But I know it is the right next step.

The real takeaway from this is not the specific tools or prompts. It is the principle that narrow agents with strict handoffs outperform one general-purpose agent trying to do everything. Each agent in my pipeline has one job, a defined input format, and a defined output format. That constraint is what makes the output usable. If you are building your own pipeline, start with the handoff contract. Define exactly what each agent receives and what it produces before you write a single prompt. The prompts are the easy part. The contracts are what make the system reliable.
