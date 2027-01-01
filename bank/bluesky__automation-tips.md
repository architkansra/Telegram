# Automation tips

# Automation That Actually Sticks

After three years of over-engineering workflows, here's what survived the "I'll fix it later" graveyard:

**Start with the boring stuff.** My first win was a 4-line Python script that renames invoice PDFs from `Invoice_20240315_ClientName.pdf` to `2024-03-15_ClientName_Invoice.pdf`. Saves me 3 minutes per file. Processes ~40/month. That's two hours back per quarter for code I wrote during a lunch break.

**Tools that earned their keep:**
- **Keyboard Maestro** (Mac) — triggers macros via typed strings. `;addr` expands to my mailing address. `;inv` opens my invoice template, fills today's date, puts cursor in the client field. 200+ expansions, maybe 50 uses/day.
- **Zapier free tier** — moves form submissions to Notion, tags them by source. 100 tasks/month covers my lead intake. Paid tier kicks in at 750; I'm not there yet.
- **cron + rsync** — nightly backup of `~/Documents/active-projects` to a Synology NAS. Zero maintenance since 2021.

**The trap:** I once spent a weekend building a Notion-to-Notion sync because I wanted "bidirectional linking." Never used it. The manual copy-paste takes 15 seconds. Automation ROI math: if the task takes <30 seconds and happens <5×/week, script it only when you're bored.

**One limitation:** Keyboard Maestro breaks on macOS updates roughly once a year. Budget 30 minutes for fixes each October. Worth it, but not "set and forget."
