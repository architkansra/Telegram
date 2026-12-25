# AI workflows

# My AI Workflow: A System That Runs in the Background

I used to spend Tuesday mornings copying form submissions into a spreadsheet, then writing follow-up emails one by one. It took about three hours and felt like assembly-line work. I rebuilt that process with an AI workflow, and now the same block takes twenty minutes.

Here is the exact setup I use.

## The four-step flow

**Step 1: Capture.**  
When someone fills out my intake form, the submission lands in Airtable. I use Airtable because it handles structured data better than a plain spreadsheet, and I can add status fields like "Drafting," "Review," and "Sent."

**Step 2: Trigger.**  
I connect Airtable to Make (formerly Integromat). Make watches for new records and kicks off the scenario the moment a submission appears. I pay about $19 a month for the automation layer.

**Step 3: Draft with AI.**  
Make sends the form data to the OpenAI API with a strict prompt: write a short, friendly follow-up email using only the details provided, do not invent pricing, and keep it under 120 words. The API returns a draft, which Make writes back into an Airtable field called "AI Draft."

**Step 4: Human review.**  
I open Airtable once a day, scan the drafts, tweak anything that sounds off, and click send through Gmail. The AI writes the first version; I make the final call.

I also run a second, smaller workflow for content. I drop a URL into a Notion table, Make pulls the page, asks the AI to summarize it into three bullet points, and pushes those bullets to a social-media scheduler. That saves me roughly forty-five minutes per post.

## The honest limitation

The trade-off is that I cannot fully let go. If I remove the human review step and let the AI send messages automatically, it occasionally hallucinates a detail or misreads the tone. Fixing one angry reply takes longer than the time saved by skipping review, so I keep a person in the loop.

## What I would tell someone starting out

Pick one repetitive task that happens at least once a week. Map the inputs and outputs before you touch any tool. Connect two apps first—usually a form and a spreadsheet—then add the AI step only after the data moves reliably. Start with a draft-and-review model rather than full automation. Once the workflow is stable, you can decide whether to remove the safety net or keep it.

The goal is not to remove yourself from the work. It is to stop doing the part that feels like copying and pasting, and spend the saved time on the part that actually requires your judgment.
