# Automation side hustles

# How I Automated a Repetitive Freelance Task and Reclaimed Time Without Losing Quality

If you’ve ever spent evenings doing the same data formatting, file renaming, or content repackaging over and over, you know how quickly that work eats into the part of your week you’d rather keep for higher-value projects. I was there a few years ago, stuck in a loop of copying tables from websites into spreadsheets, renaming dozens of assets for a client, and manually posting summaries to a newsletter. The work was reliable, but it wasn’t why I started freelancing.

I decided to build a lightweight automation system that would handle the drudgery while I stayed in control of the creative decisions. Here’s exactly how I did it, the tools I used, the numbers I saw, and the one trade-off I’ve learned to live with.

### The Problem in Concrete Terms
At the time, I was spending roughly five to six hours every week on the same three tasks:
- Scraping client data from a public web portal into a CSV
- Renaming and organizing 30–40 digital assets according to a strict naming convention
- Writing a one-paragraph summary for a weekly roundup newsletter

The tasks didn’t require deep thinking, but they demanded precision and consistency. A missed comma or a misnamed file could throw off an entire deliverable. Still, the hourly rate I was effectively earning for that labor was well below what I wanted my freelance business to support.

### The Automation System I Built
I didn’t overhaul my entire workflow. I targeted the single most repetitive element—the data entry and formatting—and built a script to handle it.

**Tools I used (all timeless, still widely supported):**
- **Python 3** as the runtime environment
- **requests** and **BeautifulSoup** to pull data from the web portal
- **pandas** for data cleaning and CSV output
- **os.rename()** with a formatting function to handle the asset naming convention
- A simple **cron-style scheduler** (built into my operating system) to run the script once a week
- **Git** for version control, so I could tweak the script without losing the working version

**The steps I followed, written as they would apply regardless of when you read this:**
1. Identify the exact input source and the exact output format the client expected. I spent one afternoon documenting the pattern: column order, CSV delimiters, file name structure (client name + project code + date + version).
2. Wrote a Python function that fetched the source page, extracted the tables, and output a clean CSV matching the expected schema.
3. Added a second function that took the CSV, iterated over file paths in a source folder, and renamed each file using the same client/project/code pattern. I added error handling so if a file was missing, the script logged it and kept going rather than crashing.
4. Tested the script on a small batch first. I ran it three times, checked every output against my manual process, and only moved to the full run when the results matched 100%.
5. Scheduled the script to run every Monday morning. I kept the output folder synced with my cloud storage, so the deliverable was ready the moment I started work.
6. For the newsletter summary, I adapted the same script to pull the newest entries, format them as Markdown, and drop them into a draft post. I still reviewed and edited the copy, but the heavy lifting—finding the links, pulling the descriptions—was done.

### The Numbers I Saw
After I deployed the script, I tracked my time for four weeks before and four weeks after. The results were clear:
- **Before:** ~5.5 hours/week across the three tasks
- **After:** ~45 minutes
