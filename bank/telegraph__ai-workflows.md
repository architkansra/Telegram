# AI workflows

# The AI Workflows I Actually Use Every Day

I have spent the last two years building AI workflows into my own work, and most of what gets written about them is either hype or vague. This is the concrete version: five workflows, the exact tools, the time they save, and the one that nearly broke my trust in the whole approach.

## Workflow 1: First-draft email triage

I get roughly 120 emails a day. I run them through a simple Zapier + Claude setup that classifies each one into four buckets: reply needed, FYI, invoice/payment, and spam-to-archive. The prompt is blunt: "Classify this email as reply, fyi, invoice, or archive. Output one word." That is it. No summarizing, no drafting replies. Just sorting.

It takes about four seconds per email and is wrong roughly once in forty. The wrong ones are almost always invoices disguised as marketing (think webinar upsells with "billing update" subject lines). I catch those in a two-minute morning skim. Net result: I spend eleven minutes on email triage instead of fifty.

## Workflow 2: Meeting notes into action items

I record meetings with Otter, export the transcript, and paste it into a prompt that extracts three things: decisions made, open questions, and action items with owners. The prompt includes a strict instruction: "If an action item has no owner, mark it UNASSIGNED. Do not guess."

That last line matters. Without it, the model happily assigns tasks to whoever spoke most. I have watched it pin a deliverable to an intern who was only taking notes. I run the output through a quick human check, then paste it into Notion. Total time: about six minutes for a one-hour meeting.

## Workflow 3: Repurposing long content

I write one long-form piece per week. From it, I generate a LinkedIn post, a short email newsletter, and three tweet-length hooks. The trick is sequencing: I do not ask for all four at once. I ask for the LinkedIn post first, review it, then feed that approved version back in as context for the shorter formats. Outputs stay consistent and I avoid the "same paragraph rewritten four times" problem.

## Workflow 4: Research compression

For any topic I need to understand fast, I collect five to eight source documents, drop them into a long-context model, and ask for a one-page briefing with cited quotes. I always read the cited passages myself. The summaries are good; the citations are the part I verify, because models will confidently quote a sentence that exists nowhere in the source.

## Workflow 5: Weekly review

Every Friday I feed the week's completed tasks, shipped work, and one frustration into a prompt that returns: what went well, what stalled, one thing to stop doing. It is less about insight and more about forcing a structured pause. I have skipped it twice. Both times the following week was worse.

## The honest limitation

Here is the trade-off nobody advertises: these workflows work because I built them around my specific job, my tools, and my tolerance for error. The email triage fails on your inbox if your senders are different. The meeting extractor assumes your meetings have clear owners. Every workflow took three to five iterations before it stopped producing garbage, and each one needs a monthly check-in to catch drift as tools update and my habits change.

AI workflows are not plug-and-play. They are small systems you maintain like you maintain a codebase. The value is real, but it is earned, not installed. Start with one workflow, make it boring and reliable, then add the second. That is the whole strategy.
