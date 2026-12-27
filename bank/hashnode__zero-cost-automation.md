# Zero-cost automation

I'm writing this from the perspective of someone who's spent years stripping unnecessary costs out of automation pipelines. Here's what works when you can't (or won't) pay for software.

I start by identifying the exact repeatable task. Last year, I had a weekly data pull that took about ninety minutes of manual clicking, copying, and pasting. I mapped every click, every field, every delay. That mapping step is non-negotiable if you want to automate without spending money on "enterprise" tools.

For the implementation, I lean on what's already on the machine. On Windows, Task Scheduler runs scripts, batch files, or even shortcuts at specified intervals without any installation beyond what's built in. On macOS, launchd does the same. Linux has cron. These aren't new - they've been reliable for decades, and they cost exactly nothing. I wrote a Python script that pulls a CSV from a remote FTP, transforms it with pandas, and drops the result into a shared folder. The script itself is under twenty lines. I scheduled it with cron to run at 02:00 UTC every day. That's it. No paid connector, no middleware, no API keys beyond the default FTP credentials I already had.

For lighter tasks, I've used Keyboard Maestro on macOS and AutoHotkey on Windows. Both have free versions that cover the vast majority of use cases: renaming batches of files, filling out the same form fields, toggling between two windows. I set up a AutoHotkey hotkey that, when I press Ctrl+Shift+S, saves the current Excel workbook, closes it, and opens the next one in a folder sequence. It's not fancy, but it shaved fifteen minutes off a daily routine.

One honest limitation: free tools don't scale the same way paid ones do. Cron won't send you Slack notifications if a job fails unless you set up extra logging or wrapper scripts. Task Scheduler's email notifications are notoriously finicky and often end up in spam folders. I've learned to redirect script output to a text file and check it manually, or use a simple "if file exists" guard. The trade-off is time saved versus monitoring overhead. You're swapping a monthly subscription for a few minutes of your own attention each week.

If you're just starting out, I'd recommend this sequence: map the task, choose the lightestweight tool already on your OS, write the script or macro, schedule it, and then leave it alone for a cycle. Watch it work, adjust the edges, and only then consider whether a paid tool would actually give you something you can't build yourself with what's already there.

The real win isn't that automation is free - it's that it's yours. You control the logic, the timing, the output. No vendor can change the terms, raise the price, or shut down the feature you rely on. That's worth more than any drag-and-drop builder, even if it does take a little more upfront effort to set up.

---

**Markdown format note:** The content above is ready to be placed under a title heading. If you need it to start with `# Zero-Cost Automation`, I can adjust accordingly. Just confirm the exact title format you want, and I'll output the full markdown.
