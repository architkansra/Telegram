# Automation side hustles

# Automation Side Hustles That Work Without Chasing Trends

I’ve built a few automation-driven side streams over the years. What started as a way to stop doing tedious manual work turned into a modest, consistent income stream that doesn’t require me to be online 24/7. The core idea is simple: use a script or a workflow tool to handle a repetitive task, then monetize the output or the time saved. Below is what I actually do, the tools I rely on, and the one trade-off I’ve learned to accept.

### The Setup: A Weekly Curated Resource Roundup

I run a small automation that pulls the most useful articles, tools, and tutorials published in the past week from a handful of trusted sources, formats them into a clean email, and sends it out every Sunday. There’s no daily posting, no social media chasing, and no content creation from scratch.

**Tools I use (and why they’ve stayed relevant):**
- **Python + `feedparser`**: I have a tiny script that fetches RSS feeds from selected sites. It filters posts by keyword tags I care about, strips boilerplate, and outputs Markdown.
- **Zapier’s “Formatter” and “Email by Zapier” steps**: The Markdown gets turned into a plain-text email and dispatched to a subscriber list I manage on a basic mailing service.
- **GitHub Actions** (scheduled): The script runs once a week, so I don’t have to think about it. If something breaks, I get an email alert, but that’s rare.

**Concrete steps I followed to get it running:**
1. Identify 5–7 sources that evergreen content (tutorials, tool reviews, industry basics) and grab their RSS URLs.
2. Write a Python script that loops through the feeds, keeps items containing your chosen keywords (e.g., “automation,” “productivity,” “API”), and writes them to a text file.
3. Set up a Zapier zap: “New File in Folder” → “Format Text” → “Send Email.” The email body is the text file; the subject line is a static “Weekly Picks” plus the week number (I avoid writing out the date).
4. Import the email list into a low-cost service (I use a simple CSV import on a platform that charges per subscriber, not per send).
5. Test, schedule the zap for Sunday morning, and let it run.

### How It Generates Income

The email itself doesn’t carry ads. Instead, I include 3–5 affiliate links to books, courses, or tools I actually use. Over time, the click-through rate settles around 2–3%, and the commissions trickle in monthly. Because the content is evergreen—the same links stay relevant for years—the income doesn’t spike or crash with “trending topics.” It’s modest, but it’s passive in the sense that I don’t need to create new content to keep it flowing.

### The Honest Trade-Off

The upfront time investment is real. Getting the script right, picking keywords that don’t date the content, and setting up the email formatting took about eight hours of focused work the first time. After that, it’s mostly maintenance: occasionally swapping a source if a site changes its RSS format, or updating an affiliate link if a program’s commission structure shifts.

The trade-off is that this side hustle doesn’t scale the way a content farm or a high-traffic blog might. You won’t hit six figures quickly. What you get is a reliable, low-maintenance stream that pays a small but consistent amount each month while requiring maybe an hour of your time every few months. If you’re looking for something that grows exponentially, this isn’t it. But if you want to automate a sliver of your routine and get a little something back without ongoing content creation
