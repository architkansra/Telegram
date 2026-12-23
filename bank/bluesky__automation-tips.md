# Automation tips

# Automation Tips That Survive Real Work

I automate the boring 10-minute tasks before I touch anything big. My rule is simple: if a task happens at least three times a week and follows the same steps, it is a candidate. If it needs judgment on every run, it stays manual.

My usual stack is n8n or Make for multi-step workflows, Zapier for quick one-trigger jobs, Google Sheets as a staging table, and Slack for alerts. A common pattern: a form submission creates a sheet row, a Slack message, and an email draft. I never let the workflow send the final email on its own. Drafts take 10 seconds to review and have saved me from more than one bad auto-send.

The workflow I use:

1. Write the manual process as a checklist with exact field names.
2. Pick one trigger and one output, nothing more.
3. Add a “dry run” branch that logs what would have happened.
4. Route failures to a separate Slack channel with the payload attached.
5. Name every node like a file: `form_to_sheet_add_row`, not `Step 3`.
6. Keep one owner per automation, even in a small team.
7. Review it once a month and delete anything unused.

The honest trade-off: automations rot. APIs change field names, rate limits tighten, and “temporary” manual fixes become permanent. I budget 30 minutes a month per active workflow for maintenance. If I am not willing to spend that, I do not build it.
