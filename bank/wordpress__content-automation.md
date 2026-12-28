# Content automation

# How I Run a Content Site Without Writing Every Post Myself

I built my first content site by hand. I wrote every headline, sourced every image, and hit publish at midnight. It worked until I had three sites and zero free time. That was when I stopped writing every word and started building a pipeline instead.

## What my automation actually does

It does not replace my judgment. It handles the repetitive parts: pulling topic ideas, generating first drafts, formatting for WordPress, and scheduling. I still edit every piece before it goes live. The machine writes the rough draft; I write the final version.

## The tools in my stack

- **Airtable** for the content calendar. Each record holds the topic, target keyword, audience, tone, draft link, and publication status.
- **Make** to move data between apps. It watches Airtable and triggers the next step when a record changes status.
- **OpenAI’s API** to generate article drafts from a structured prompt.
- **WordPress REST API** to push the finished draft directly into a site as a pending post.
- **Google Sheets** as a backup log of every automation run, including errors and costs.

## The workflow, step by step

1. I add a row in Airtable with the topic, keyword, intended audience, and tone. I set the status to "Queued."
2. Make watches that Airtable base. When a record flips to "Queued," the scenario starts.
3. The scenario sends a prompt to the LLM: write a 900-word article with H2 headers, place the keyword in the first paragraph, and end with a clear call to action.
4. The draft returns as plain text. Make strips out formatting artifacts and sends it to WordPress via the REST API as a "Pending Review" post.
5. I log in to WordPress, read the draft, rewrite the introduction, add internal links, insert images, and hit publish or schedule.

## Numbers that matter

A single run costs roughly $0.04 to $0.12 in API fees, depending on length. The full setup takes about four hours the first time. Once running, producing a draft takes under two minutes. I typically queue ten topics at once and spend Friday morning editing the batch before scheduling them for the following two weeks.

## The honest limitation

Automation amplifies whatever you feed it. If your topics are thin or your prompts are vague, you will publish a lot of forgettable content very quickly. I have deleted more auto-generated drafts than I have published because the angle was wrong or the facts were shallow. The time you save in drafting gets spent in editing, and there is no way around that trade-off.

## How I keep quality control

No draft moves from Airtable to WordPress without a human read-through. I check three things: does the introduction hook the reader, are the claims accurate, and does the piece actually answer the keyword’s intent? If any answer is no, I rewrite or scrap it. I also limit automation to informational and list-style posts. Reviews, opinion pieces, and case studies always start with me.

## What to expect

Content automation works best as a force multiplier, not a replacement for editorial oversight. Build the pipeline once, set clear rules for what gets automated, and reserve your own time for the parts that build trust with readers. The system handles volume; you handle value.
