# Zero-cost automation

I spent years frustrated by repetitive digital tasks that ate up hours each week. Copy-pasting form responses into spreadsheets, renaming files, checking email filters—these chores didn't require creativity, just consistency. What I needed was a way to let the computer handle the boredom while I focused on things that mattered.

**Start with a free spreadsheet**
Google Sheets is more than a calculator. Its built-in Apps Script editor lets you write small JavaScript snippets that run automatically. I once set up a sheet that automatically emailed a client whenever a new row was added, with no third-party service required. To do this, I opened the Script editor, pasted a simple trigger function, and assigned it to the "On edit" event. The script read the new row, formatted a message, and sent it via Gmail API—all for free.

**Visual automation without a credit card**
Make (formerly Integromat) offers a free tier that includes 1,000 operations per month. That’s enough to string together a handful of actions: "When a new file appears in this folder, move it to another folder, then post a message to a Slack channel." I built a workflow like this in under an hour. The interface is drag-and-drop: pick a trigger, add an action, map the data fields, and save. If you exceed the limit, you simply wait until the next month or upgrade selectively. The platform doesn’t lock you into a proprietary format; exports and imports work across most services.

**Python for the things the visual tools miss**
When a task required logic that a drag-and-drop builder couldn’t express, I turned to Python. A 30-line script using `os` and `shutil` can rename and reorganize thousands of files in seconds. For web-based repetition, `playwright` or `selenium` automates clicks, fills, and submissions without paying for a SaaS product. I once used a Python script to harvest contact pages from 50 domains, extract the email addresses, and dump them into a CSV. The script ran overnight, and the only cost was the electricity my laptop used.

**A concrete, repeatable pattern**
1. List the exact task you do more than twice a week.
2. Check if your existing tools (Sheets, Outlook, your OS’s built-in automator) can handle it with a small script or setting.
3. If not, sign up for the free tier of Make or IFTTT and map the trigger-and-action.
4. Write a minimal Python or Bash script for the edge cases.
5. Test it once, then let it run on a schedule. Most free tiers allow daily or hourly triggers; use them.

**The honest limitation**
Free automations always have a ceiling. Either you hit the operation limit on a platform, or you spend more time maintaining scripts than doing the original task. I’ve abandoned workflows because the free tier’s quota felt too restrictive, and because a platform changed its API without notice. The trade-off is clear: you save money, but you invest time in setup and occasional troubleshooting. If a task is truly critical and high-volume, a paid tool may eventually make more sense—but for most routine digital chores, the free path is more than sufficient.

**Final thought**
Zero-cost automation isn’t about doing everything for free; it’s about identifying which tasks actually earn their keep when automated, and using the tools you already have to remove the drudgery. The systems I’ve described have been running reliably for years without a single subscription fee, and they’ll continue to work as long as the platforms they rely on exist. If you’re tired of doing the same digital task twice, start with a spreadsheet or a free visual builder—the return on investment is immediate, and the only thing you risk is the time you spend setting it up.
