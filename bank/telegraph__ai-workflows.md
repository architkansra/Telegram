# AI workflows

# The AI Workflow System That Took Me From 10 Hours to 4

When I started using AI tools, I used them one at a time. Ask a question, get an answer, copy it, paste it somewhere, move on. That is not a workflow. That is a fancy search engine with a personality.

The shift happened when I started treating AI outputs as inputs for the next step. Chain the tasks, and the whole thing compounds. Here is the exact system I run now, the tools I use, the order I run them in, and the one place it still breaks.

## The Core Idea: Output Becomes Input

A workflow is not "use AI to write a blog post." A workflow is a pipeline where each stage hands a structured artifact to the next stage. The artifact matters more than the prompt.

My default pipeline for a long-form article looks like this:

1. Research dump
2. Angle selection
3. Outline
4. Draft
5. Edit pass
6. Format and publish prep

Each stage produces a file. Each file has a defined shape. The next stage reads only that shape. This is what makes it fast and repeatable.

## Stage 1: Research Dump (45 minutes down to 12)

I start in Perplexity with a single broad question, then follow up with three narrower ones. I ask for citations and export the citations list. Then I paste the whole thread into a Claude project folder named "Source Material" and ask it to produce a JSON-style summary: key claims, supporting quotes with sources, and counterarguments.

The output is not prose. It is a structured list. That structure is what saves time later, because the drafting stage never has to re-read the original articles.

## Stage 2: Angle Selection (10 minutes)

I feed the structured research into a prompt that asks for five possible angles, each with a one-sentence thesis and a target reader. I pick one. I do not let the model pick. The model is good at generating options and bad at choosing, and the choice is the part that defines whether the piece is worth writing.

## Stage 3: Outline (15 minutes)

One prompt, one output. The outline must include H2s, a one-line purpose for each section, and a planned transition sentence between sections. If the transition sentence cannot be written, the sections are not in the right order. This single check has caught more structural problems than any editor I have worked with.

## Stage 4: Draft (40 minutes down to 20)

Here is where people lose time. They ask the model to "write the article." That produces generic slop. Instead I draft section by section, passing in the outline, the source JSON from stage 1, and the specific claim that section must make. Each section gets its own prompt. I paste them together at the end.

Drafting section by section also means I can stop after any section and resume later without losing context.

## Stage 5: Edit Pass (30 minutes)

I run three separate edit prompts, in order, and never combine them:

1. "Cut 20 percent of words without losing any claim."
2. "Flag every sentence that makes a claim not supported by the source JSON."
3. "Rewrite the intro and outro so they connect to the thesis in one sentence."

Combining these into one prompt produces mediocre results on all three. Separating them gives me three clean passes.

## Stage 6: Format and Publish Prep (15 minutes)

I paste the final draft into a Notion template that has the SEO fields, meta description slot, and social snippets already structured. A small Zapier automation watches the Notion database and creates a draft in WordPress when a row moves to "Ready." I still hit publish manually. I do not trust automation with the publish button.

## The Numbers

Before this system, a 1,500-word researched article took me about ten hours spread across three days. With the system, the same article takes about four hours in one sitting, and the quality is higher because the edit passes catch things I used to miss.

The time savings come mostly from stages 1 and 4. Research compression saves roughly 30 minutes. Section-by-section drafting saves another 40 because I am not fighting generic output.

## The Honest Limitation

The system breaks when the source material is thin. If stage 1 produces a weak research JSON, every downstream stage inherits that weakness. I have published thin articles because I was too lazy to go back and re-research, and they performed exactly like thin articles. The pipeline amplifies whatever you feed it. Garbage in, faster garbage out.

The fix I use: a 10-minute "source audit" before stage 2 where I check whether I have at least three independent claims with citations. If not, I loop back to research. That single gate has saved me more embarrassment than any prompt engineering trick.

## Tools Used

- Perplexity for cited research
- Claude (project folders) for structuring and drafting
- Notion for the publish template
- Zapier for the WordPress draft creation
- A plain text editor for the edit passes, because rich text editors fight with AI output

## If You Build One Thing

Build the outline stage with the transition-sentence check. It is the smallest change with the largest effect. Everything else in this system is a refinement of that one habit: force a decision at every stage, and make the decision visible in a file.
