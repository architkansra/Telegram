# Content automation

# How I Automate Content for My Niche Sites

I publish 12 articles a week across three niche sites and spend about four hours a week touching the keyboard. The rest runs on a pipeline I built and rarely adjust. Here is the exact setup, the tools I pay for, and the one trade-off I accept every time I hit publish.

## The stack

- **Airtable**: holds the content backlog. Each record has fields for keyword, target word count, status, draft link, and publish date.
- **Make**: watches the Airtable base and moves content between apps when a status changes.
- **OpenAI API**: generates the first draft based on a prompt template I saved in a Google Doc.
- **WordPress**: receives the final draft via the REST API and schedules it.
- **Canva**: creates the featured image from a template, pulled through Make.

Total monthly tool cost runs about $90. API usage for writing averages $0.03 per article.

## The workflow, step by step

1. **Queue the idea.** I drop a keyword into Airtable and set the status to "Approved." I do not write the article myself at this stage.
2. **Trigger the draft.** Make detects the status change, pulls the keyword and word count target, and sends them to the OpenAI API with my prompt template. The template asks for an H2 outline, 1,200 words, no fluff intro, and a specific tone.
3. **Review in a doc.** The API response lands in a Google Doc linked to the Airtable record. I open it and edit for 15 to 20 minutes. I cut repetitive phrases, add one real example from my own testing, and rewrite the conclusion so it does not sound like a summary.
4. **Generate the image.** Make sends the article title to Canva, which outputs a 1200 x 630 featured image using my brand template.
5. **Publish to WordPress.** Make pushes the edited text and image to WordPress as a draft post. I log in once a week, glance at the queue, and schedule everything for the next seven days.

From approved keyword to scheduled post takes about 45 minutes of machine time and 20 minutes of my time.

## The honest limitation

Automated drafts are structurally sound but thin on original insight. If I publish them untouched, the site earns traffic for a few weeks and then flatlines because readers bounce. The trade-off is that I must spend roughly 20 minutes per article injecting personal experience and tightening the voice, or the automation produces content that ranks but does not convert. I treat the machine as a first-draft writer, not a replacement for editorial judgment.

## What I would do differently if starting over

I would begin with one site and one keyword category instead of three sites at once. The automation breaks when the prompt template is vague, and debugging three simultaneous workflows is harder than debugging one. I would also set a hard rule: no article goes live without at least one sentence that could not have been written by a model trained on public data.

Content automation works when you use it to remove the blank page, not to remove the publisher.
