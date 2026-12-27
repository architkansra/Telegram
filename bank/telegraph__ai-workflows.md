# AI workflows

# How I Built an AI Workflow That Writes and Publishes Client Articles

A single broken API connection once cost me an afternoon and $47 in lost client billing. That failure taught me to build workflows with manual checkpoints instead of fully autonomous pipelines. Here is the exact system I use now to move a client brief from a spreadsheet to a published article without touching the keyboard for every sentence.

## The stack

I run the workflow on four tools:

- **Google Sheets** as the intake database
- **Make.com** as the automation glue
- **OpenAI API (GPT-4)** for drafting
- **WordPress REST API** for publishing

Total monthly tool cost sits around $60, not including my time.

## The workflow, step by step

**Step 1: Intake**  
I add a row to a Google Sheet with four columns: client name, article topic, target word count, and tone notes. A status column starts at "Pending."

**Step 2: Trigger**  
Make.com watches the sheet. When the status flips to "Pending," the scenario grabs the row data and passes it into an OpenAI completion module.

**Step 3: Drafting**  
I use a saved prompt template with variables inserted from the sheet:

```
Write a {target_word_count}-word article about {topic} for {client_name}.
Tone: {tone_notes}.
Include an H1 headline, three H2 sections, and a short conclusion.
Do not invent statistics. If you reference a study, cite it plainly.
```

I set temperature to 0.7 and max tokens to 2,500. The model returns a draft in plain text.

**Step 4: Human checkpoint**  
Make.com pushes the draft into a second Google Sheet tab labeled "Review." I open it, read the full draft, fix any hallucinated claims, and change the status to "Approved" or "Reject." If I reject it, the workflow stops and I rewrite the prompt for that client.

**Step 5: Publish**  
When I mark a draft "Approved," Make.com sends the H1 and body text to WordPress via the REST API as a draft post. I log into WordPress, add the featured image, schedule the post, and hit publish.

**Step 6: Invoice**  
The scenario logs the completed article in a separate billing sheet. At the end of the month, I multiply the approved article count by my per-article rate and send the invoice.

## The numbers

I handle roughly 12 articles per client per month. Each article takes me about 18 minutes of review and publishing time, down from roughly 90 minutes when I wrote everything from scratch. My effective hourly rate on the writing portion has roughly tripled since I added the workflow, though the editing step still cannot be fully handed off.

## The honest limitation

The trade-off is that the AI regularly invents plausible-sounding sources or misstates niche industry details. I cannot publish anything without reading it first, which means the workflow saves drafting time but not review time. If I skip the checkpoint, error rates climb fast enough to damage client trust.

## What I would change

If I were building this again, I would add a plagiarism scan step between drafting and review. I have caught near-duplicate phrases twice, and an automated check would have flagged them before I wasted time reading them.
