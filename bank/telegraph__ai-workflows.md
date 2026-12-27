# AI workflows

# My AI Workflow for Hands-Off Online Earnings

I used to write every draft by hand, move it into a scheduler, and chase the publish button myself. It ate my mornings. Now I run an AI workflow that takes a raw idea and turns it into a published piece without me touching the keyboard for most of the steps.

Here is the exact setup.

## The trigger

I keep a Google Sheet with three columns: topic, target word count, and status. When I type a one-sentence topic into a new row and set the status to "Ready," the workflow starts. I use Make.com to watch that sheet. As soon as a row flips to "Ready," Make passes the topic to the next module.

## The outline stage

Make sends the topic to the OpenAI API with a prompt that asks for a six-point outline and a suggested title. The API returns plain text. Make writes that outline back into the same Google Sheet row, in a column called "Outline," and changes the status to "Outline Ready."

I check the sheet once a day. If the outline looks thin, I edit it directly in the cell and set the status back to "Ready." If it looks good, I set the status to "Write."

## The drafting stage

When the status hits "Write," Make calls the OpenAI API again, this time section by section. It feeds the outline heading plus the target word count, and asks for 300 to 400 words per section. It appends each section into a single document in Google Docs.

To keep the facts grounded, I added a Perplexity API step before each section is written. It searches for three recent sources on the subtopic, and Make inserts those URLs as footnotes at the end of the document. I do not let the AI invent citations.

## The publish stage

Once the full draft is in Google Docs, Make converts it to HTML and sends it to WordPress as a draft post. It also sends me a Telegram message with the post title and a link to the WordPress editor. I open the link, skim for tone, hit publish, and change the sheet status to "Done."

## The numbers

Before this workflow, one article took me about four hours from idea to publish. Now the same article takes about twenty minutes of my time, mostly reviewing the outline and giving the final publish click. I run eight pieces through this system each week. The API costs run roughly $12 to $18 per month at that volume, plus the Make.com subscription.

## The honest limitation

The biggest trade-off is voice. The drafts are clean and accurate, but they sound like the AI unless I spend ten minutes rewriting the introduction and adding a personal example. If I skip that edit, readers can tell, and engagement drops.

If you want to copy this, start with just the Google Sheet and Make.com. Add the AI writing step only after you trust the trigger. Do not try to automate the whole chain on day one.
