# AI workflows

# How I Run a 4-Step AI Workflow That Saves Me 12 Hours a Week

I used to spend three hours on a single task each week: turning a pile of notes into a finished article, a newsletter, and three social posts. The work was repetitive, and the bottleneck was never ideas—it was formatting, condensing, and reformatting the same material for different channels.

The workflow below fixed that. It is not clever. It is deliberately boring, and that is why it holds up.

## Step 1: Capture everything into one ugly document

I keep a single running note in Notion called "Raw Material." Every idea, quote, link, or half-formed thought goes there with no structure. I do not organize during capture. The only rule is that each entry gets one tag: *idea*, *data*, *story*, or *objection*.

When I am ready to produce something, I copy the relevant entries into a plain text file. That file becomes the only source of truth for the workflow. If it is not in the file, it does not exist.

## Step 2: Ask for an outline, not a draft

My first prompt to the model is narrow: "Read the notes below. Propose three possible outlines for a 1,200-word article. Each outline must use only facts and claims present in the notes. Do not invent examples. Label each outline A, B, or C."

I run this in Claude when I need careful reasoning, or in ChatGPT when I want faster iteration. The constraint "only facts present in the notes" is the single most important line. Without it, the model fills gaps with plausible-sounding filler, and I end up fact-checking fiction.

I pick one outline and paste it back with the instruction: "Expand outline B into a full draft. Keep each section under 200 words. Use short sentences. No transitions like 'Furthermore' or 'Moreover.'"

## Step 3: The editing pass is mine, not the model's

Here is where I diverge from most people using AI for content. I do not ask the model to "polish" or "improve" the draft. Those prompts produce a house style that sounds like every other AI article.

Instead, I edit by hand with a checklist:

- Cut the first paragraph entirely. AI introductions are almost always throat-clearing.
- Replace every abstract noun ("efficiency," "productivity") with a concrete number or action.
- Read it aloud. Any sentence I stumble on gets rewritten shorter.
- Add one personal detail per section that no model could know.

That last item is the real work. The model gives me scaffolding. The practitioner detail—the time I lost a client over a late invoice, the spreadsheet cell that broke the formula—is what makes the piece mine.

## Step 4: Repurpose with a template, not a prompt

For the newsletter and social posts, I do not ask the model to "repurpose" the article. That produces watered-down versions.

Instead I use fixed templates. For the newsletter: one hook sentence, three bullet takeaways, one question for reply. For social: the strongest single claim from the article, followed by the one number that supports it, followed by a link.

I paste the finished article into a short prompt: "Extract the single strongest claim and the most specific number that supports it. Output in this format: CLAIM: ... / NUMBER: ..." Then I drop those two pieces into the templates manually.

## The tools and numbers

- Notion for raw capture (free tier is enough)
- Claude or ChatGPT for outline and draft ($20/month each; I use whichever is faster that day)
- A plain text editor for the final edit (I use VS Code with spellcheck)
- Total time: 45 minutes versus the previous 3 hours
- Cost: about $40/month in subscriptions

## The honest limitation

This workflow assumes the raw material is good. If my notes are vague, the outline will be vague, and the draft will be vague with better grammar. The model amplifies whatever I feed it. On weeks when I have not been capturing ideas, the workflow produces nothing worth publishing, and I would rather post nothing than post a polished empty article.

The 12 hours I save are real, but they are hours of formatting, not thinking. The thinking still has to happen somewhere upstream.
