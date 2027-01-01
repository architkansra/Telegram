# AI workflows

# How I Built an AI Work That Runs My Content Pipeline

I used to spend four hours every week copying product descriptions into a spreadsheet, rewriting them for three different platforms, and emailing the final versions to clients. The work was repetitive, and I kept making the same typo in the same place. Now a script handles it while I sleep, and I spend my time on the parts that actually require judgment.

Here is the exact setup I use, what it costs, and where it still needs me.

## The stack I actually pay for

I run everything through four tools:

- **Airtable** as the source database. Each row is one project with fields for raw input, target platform, tone, and final output.
- **Make** (formerly Integromat) as the glue. It watches Airtable for new records and passes data between services.
- **OpenAI API** for the rewriting and classification. I use the gpt-4o-mini model because it is cheap and fast enough for short copy.
- **Slack** for alerts when a workflow finishes or fails.

Total monthly cost: about $47 across API usage and tool subscriptions. That replaced a freelance virtual assistant I was paying $600 a month to do the same copying and pasting.

## The workflow, step by step

The core automation has 12 steps. Here is how it flows:

1. A new row appears in Airtable with raw product notes and a target platform.
2. Make triggers instantly and pulls the row data.
3. Make sends the raw notes to OpenAI with a system prompt that defines the brand voice and character limits.
4. OpenAI returns three variations: short, medium, and long.
5. Make writes those variations back into separate Airtable fields.
6. A second OpenAI call checks each variation against a list of banned phrases and flags anything that sounds too salesy.
7. Make routes flagged rows to a "needs review" view in Airtable.
8. Clean rows move to a Google Sheet where my team schedules them.
9. Make sends a Slack message to the content channel: "New copy ready for Project X."
10. If any step returns an error, Make retries once, then posts an error log to a private Slack channel.
11. I review the flagged rows once a week and approve or edit them manually.
12. Approved rows get marked "done" and the row is archived.

The prompt I use for the rewrite step looks like this:

```
Rewrite the following product notes for Instagram. Maximum 125 characters. Tone: helpful, not hypey. Do not use exclamation points. Output only the copy, no labels.

{{Raw Notes}}
```

## What the numbers look like

Before automation, one batch of 50 products took me about five hours. Now the same batch processes in roughly eight minutes. I review maybe 10 percent of the output because the AI occasionally invents a feature or misses a brand constraint.

Error rate: about 7 percent of runs need manual intervention. Most failures happen when the input data is missing a required field, not because the AI wrote bad copy.

## The honest limitation

The trade-off is brittleness. If Airtable changes a field name or OpenAI tweaks its response format, the chain breaks and I spend an afternoon debugging JSON parsing errors instead of writing. I keep a mirror spreadsheet updated weekly so I can run the process manually if the automation goes down for more than a day.

## How to start without breaking anything

Pick one repetitive task that follows the same pattern every time. Map it on paper before you touch any software. Connect only two tools at first—usually your database and the AI API—and test with ten samples before you turn it on for live data. Add error handling and notifications before you add more steps. Autom
