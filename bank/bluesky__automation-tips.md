# Automation tips

# Automation Tips: What Actually Saves Time (and What Wastes It)

I've spent the last three years automating parts of my freelance workflow. Some automations saved me hours. Some cost me hours. Here's the honest breakdown.

**Start with the boring stuff.** The best automations aren't clever — they're repetitive. I automated invoice generation with a simple Google Sheets script + Zapier → PDF → email. Took 4 hours to build. Saves me about 2.5 hours every month. ROI hit at month two.

**My actual stack:**
- Zapier (free tier, 100 tasks/month) for connecting Gmail → Notion → Slack
- n8n (self-hosted on a $5 DigitalOcean droplet) for anything needing logic branches
- Keyboard Maestro on Mac for text expansion — my most-used automation by far. Typing `;;inv` expands to my full invoice template. 30 seconds saved per use × ~40 uses/week = 20 min/week
- cron jobs on a VPS for nightly database backups and report generation

**The rule I follow:** Automate only what you do at least 3 times a week. Anything less, the maintenance cost exceeds the savings.

**The trade-off:** Every automation is a dependency. When Zapier changes their API or a website redesigns their login page, your flow breaks. I budget roughly 2 hours/month just fixing broken automations. That's the real cost nobody mentions.

**Start here:** Pick ONE task you did three times this week. Time how long it takes manually. Then build the automation. If it breaks in month one, you probably over-engineered it. Simplify.

The goal isn't zero human involvement. It's zero wasted human attention.
