# Zero-cost automation

# Zero-Cost Automation: A Practical Playbook I Actually Use

I started automating with no budget because I had to, not because it was elegant. The lesson I kept relearning: automation is mostly about removing repeated decisions, not buying tools. A spreadsheet, a cron job, and a webhook can carry more weight than a stack of paid platforms.

## Step 1: Audit the work before touching tools

I keep a simple table with four columns: task, frequency, minutes per run, and failure cost. I do not automate anything that takes less than two minutes unless it happens constantly or causes an embarrassing mistake.

My rule of thumb: automate only when setup time is less than ten runs of the manual task. If renaming files takes three minutes and happens twenty times a month, a twenty-minute script pays for itself in seven runs.

Example entries from my own list:

- Rename and sort downloaded invoices: 2 minutes per run, 30 runs per month
- Copy form responses into a tracking sheet: 4 minutes per run, 15 runs per month
- Send a follow-up reminder after a missed payment: 5 minutes per run, 8 runs per month

I sort by `minutes × frequency`, then automate from the top.

## Step 2: Use a free stack in layers

I think in layers instead of chasing one “all-in-one” tool.

**
