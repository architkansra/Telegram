# AI workflows

# Building AI Workflows That Actually Save Time

I started automating with AI because I was tired of copying text between a spreadsheet and a chat window. The first version was a mess. It took three tries to get the prompt right, and the output needed so much editing that I saved no time at all. After six months of rebuilding the same pattern for different clients, I settled on a repeatable stack and a set of rules that keep the workflow stable.

## The stack I use

- **Make.com** as the orchestration layer. It watches for new rows and passes data between apps without me writing glue code.
- **OpenAI API** (GPT-4) for generation. I use the API rather than the chat interface so the workflow runs unattended.
- **Google Sheets** as the input database. Each row is one job: a URL, a draft, or a raw transcript.
- **Airtable** as the output database. Approved results land here before I publish them anywhere.
- **Slack** for alerts when a run fails or needs manual review.

Total monthly cost for a moderate volume is roughly $15 to $25 in API tokens plus platform subscriptions. That is cheaper than hiring a virtual assistant for the same volume, but it is not free.

## A concrete example: content repurposing

Here is the exact flow I run for turning long-form articles into newsletter and social drafts.

**Step 1: Trigger.** A new row appears in Google Sheets with three columns: source URL, target platform, and tone notes.

**Step 2: Fetch.** Make pulls the article text using an HTTP module. I strip navigation and ads before sending it to the model, otherwise the prompt gets bloated with boilerplate.

**Step 3: Summarize.** I send the cleaned text to the API with a system prompt that instructs the model to extract five key points and one contrarian take. Temperature is set to 0.4. Max tokens: 600.

**Step 4: Draft.** A second API call turns those points into a 300-word newsletter draft and three social posts. I use few-shot examples—two previous issues I wrote by hand—so the voice matches my house style.

**Step 5: Review queue.** The outputs write back to Airtable in a "Draft" status. I get a Slack message. I read each draft, make edits, and change the status to "Approved."

**Step 6: Publish.** Approved rows move to a second sheet connected to my publishing tools. I still hit the final publish button myself.

I process about 40 articles a month this way. Doing it manually took me roughly five hours. The automated run takes eight minutes of compute time plus twenty minutes of my review. That is a four-hour saving per month, which pays for the stack quickly.

## Prompt rules that keep it stable

I learned these the hard way after several chains produced garbage at scale.

- **Keep prompts under 400 words.** Long instructions get ignored in the middle.
- **Use one task per API call.** Chaining five requests into one prompt usually fails on at least one of them.
- **Name the output format explicitly.** I ask for JSON or bullet lists with fixed headers so Make can parse them without breaking.
- **Log every input and output.** I save the raw API response to a separate tab. When something looks wrong, I can see whether the prompt or the source text caused it.

## The honest limitation

The trade-off is fact-checking. The model occasionally states a statistic or a date with total confidence when it is not in the source text. I have to verify every output before approving it, which eats back about 20 percent of the time saved. For high-stakes topics—finance, health, legal—I do not let the workflow touch
