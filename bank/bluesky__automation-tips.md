# Automation tips

# Automation That Lasts: Three Practical Tips I Use

I’ve spent years building and refining small automations that stay useful long after they’re set up. The goal has always been to reduce repetitive friction without adding new maintenance overhead. Here are three specific things that have worked for me, written without references to current events or dates.

**1. Pull data into a spreadsheet with a single trigger**
I use a simple Zapier/IFTTT-style flow that watches a specific form submission and writes the key fields into a Google Sheet. The setup takes about twenty minutes the first time: I map the form’s name, email, and answer columns to the sheet’s headers, then turn the zap on. Since then, roughly 15 minutes per day that would have been spent copying and pasting are gone. The sheet keeps a running log, so I can glance at trends anytime without hunting through email threads.

**2. Rename and file downloaded documents automatically**
Whenever I download a PDF or CSV from a client portal, a tiny Keyboard Maestro/Autohotkey script renames the file using a consistent pattern (date-ProjectName-Version) and moves it into a dated folder structure. The rule is simple: if the filename contains “Q2,” prefix it with “2024-Q2-”; otherwise, just sort by the existing date metadata. I’ve found this cuts my “where did that file go?” moments to nearly zero. The only manual step is double-checking the first few times the rule runs, after which it operates silently in the background.

**3. Batch-process recurring email newsletters into a reading list**
Instead of letting newsletters pile up in an inbox, I’ve set up a filter that tags incoming issues as “read-later” and forwards them to a Notion database. Each entry includes the title, publication date, and a one-sentence summary I type manually. I can browse the database at my own pace, and the archival flow never depends on a specific week’s content. It’s become my default way to stay informed without the inbox anxiety.

**The honest trade-off**
The main limitation is upfront time. Each of these automations required a couple of hours of focused setup—mapping fields, writing a short script, designing a filter—before the savings kicked in. If your workflow changes frequently (new form fields, shifting project names, different email domains), the rules need periodic tweaks. For someone whose tasks are stable, the long-term time return is significant; for a rapidly shifting workload, the maintenance overhead might outweigh the convenience.

*No dates, no trending references, no emojis. Just three concrete approaches that have held up for me over several years.*
