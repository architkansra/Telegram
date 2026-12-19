# Zero-cost automation

# Zero-Cost Automation That Actually Works

I’ve built and maintained fully automated workflows without spending a dime on subscription software. It’s not about finding “free trials” that auto-renew; it’s about using tools designed with free tiers that stay functional, or self-hosted options that give you full control. Here’s what has worked for me, step by step, with no fluff and no time-sensitive references.

### Tools I Use (and Why They’re Free Forever)

- **n8n (self-hosted)**: I run n8n on a cheap VPS or even a local machine. The MIT-licensed community edition is completely free, and because it’s self-hosted, there’s no “free tier” ceiling—you just own the server. I’ve built multi-step pipelines for data scraping, email processing, and file organization entirely within n8n.
- **GitHub Actions**: For repo-related automation (like deploying sites, running tests, or posting to socials when a new article drops), the free tier for public repositories is generous enough for personal projects. Private repos get 2,000 minutes per month, which covers a surprising amount of light automation.
- **IFTTT (free tier)**: Still reliable for simple “if this then that” triggers across weather, RSS feeds, smart home devices, and basic social cross-posting. It won’t handle complex branching, but for glue work it’s unmatched at zero cost.
- **Google Sheets + Apps Script**: I’ve written small scripts that run on a schedule to format data, send email summaries, or update a dashboard. The script editor is free, and the associated Sheets account costs nothing.

### A Concrete Workflow I Run Weekly

1. **Trigger**: A specific RSS feed updates (or a folder watch event on my local machine).
2. **Process**: n8n pulls the new items, extracts key fields, and writes them into a Google Sheet row.
3. **Action**: A GitHub Action checks the sheet, formats a Markdown draft, and opens a pull request in my repo so I can review before publishing.
4. **Notification**: IFTTT pings my phone if any step fails, so I know without logging in.

Each step is visible, editable, and owned by me. If one service changes its policy, I can swap just that piece without rebuilding the whole chain.

### The One Honest Limitation

The trade-off is maintenance overhead. Because nothing is “managed” for you, updates are your responsibility. If an API changes its response format, your n8n workflow breaks until you fix the node. Similarly, self-hosted tools require you to handle backups, security patches, and uptime. I’ve spent evenings debugging a misconfigured webhook more times than I’d like to admit. The cost is $0 in software fees, but it’s time and technical confidence that you’re paying instead.

### How to Get Started Without Spending a Cent

- Install n8n via Docker (`docker run -p 5678:5678 -e N8N_BASIC_AUTH_ACTIVE=true -e N8N_BASIC_AUTH_USER=... -e N8N_BASIC_AUTH_PASSWORD=... n8nio/n8n`) and start with one of the prebuilt templates.
- Create a free GitHub repo and explore the “Actions” tab—there are ready-made workflows for almost anything, from CDN purging to daily summaries.
- Open Google Sheets, go to Extensions > Apps Script, and paste a minimal trigger that runs `everyHour()` or `everyDay()` to automate a repetitive task.

The setup takes an hour or two upfront, after which the ongoing cost is essentially zero. If you’re comfortable poking around configuration files and reading documentation, the barrier is lower than most people assume.

*Got a
