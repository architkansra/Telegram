# AI workflows

# Building an AI Workflow That Runs Without Me

I started using AI inside my online earning system because I was spending too many hours on the same repetitive tasks: researching leads, writing first-draft emails, and reformatting content for different platforms. My goal was not to hand over judgment to a model. It was to move data between tools and produce rough drafts so I only edit instead of starting from a blank page.

Here is the workflow I actually run, the tools I use, and where it still falls short.

## The lead qualification loop

This is the workflow that touches revenue most directly. When someone fills out an intake form on my site, their details land in a Google Sheet. From there, an automation platform watches for new rows and kicks off a multi-step process.

**The stack:** Google Sheets, Make, OpenAI API, Airtable, Gmail.

**The steps:**

1. A new submission appears in the sheet with name, company, website, and a short message.
2. Make detects the row and packages those four fields into a JSON payload.
3. The payload goes to the OpenAI API with a system prompt that asks the model to score lead fit from 1 to 10, summarize the company in one sentence, and flag any missing information.
4. If the score is 7 or higher, Make generates a personalized outreach email draft using the summary and the lead’s message as context.
5. The draft lands in Gmail as a draft, not a sent email. I review it, tweak one or two sentences, and send it manually.
6. The score, summary, and draft status are written back to an Airtable base so I have a searchable record.

**Concrete numbers:** I run roughly 150 records through this loop each month. API token cost averages about $0.02 per record, or roughly $3 total. Compared to manually researching and scoring each lead, it saves me about five hours per week.

## The content repurposing loop

The second workflow handles long-form content. I record a video or podcast episode, upload the transcript to a folder, and the system turns it into platform-specific drafts.

**The stack:** Dropbox, Make, OpenAI API, Notion.

**The steps:**

1. A new transcript file appears in a Dropbox folder.
2. Make reads the file and sends it to the OpenAI API with three separate prompts: one for a 300-word newsletter summary, one for five Twitter/X-style posts, and one for a LinkedIn article outline.
3. Each output is saved as a separate page in a Notion database tagged with the original content date and format.
4. I open Notion, edit the drafts, and schedule them.

**Concrete numbers:** One hour-long transcript produces roughly eight usable draft assets. Editing them takes me about 45 minutes. Doing the same work from scratch would take closer to three hours.

## Where I still spend time

The honest limitation is drift. A prompt that produces tight, usable output can start returning generic or overly wordy responses after a model update, and I do not always notice immediately. I now audit every active prompt once a month, and I keep a spreadsheet of prompt versions so I can roll back if quality drops. I also never let the system send email without my approval. Automating the draft saves time, but automating the send would eventually cost me a client relationship.

If you are building your own version, start with one narrow task, hard-code the rules around it, and add a human review step before anything goes live. The workflow should handle the grunt work; you should still handle the judgment.
