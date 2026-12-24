# Automation side hustles

# Three Automation Side Hustles That Age Well

I’ve spent years tinkering with scripts, scrapers, and low-code workflows. What started as a way to save time on repetitive tasks turned into a few reliable side income streams that still run months—or years—later without daily attention. If you’re looking to build something similar, here are three that have held up, the specific tools I use, and the one trade-off I’ve learned to live with.

### 1. Passive PDF Report Aggregation
I noticed that several industry newsletters and research firms publish weekly PDFs with the same structure: a summary, a data table, and a “key takeaways” section. I wrote a Python script that downloads the latest PDFs, extracts the tables using `tabula-py`, and rewrites the key points in a clean Markdown file hosted on a GitHub Pages site. 

- **Tool stack:** Python, `tabula-py`, `pdfminer.six`, GitHub Actions (scheduled daily), GitHub Pages.
- **Numbers:** The script processes about 12 PDFs per week, each taking ~45 seconds. The resulting page gets roughly 300 monthly pageviews from people searching for the specific topic, and I monetize it with unobtrusive display ads.
- **Steps:** 
  1. Identify 3–5 publications that release regular, structured PDFs.
  2. Write a scraper that extracts tables/text and reformats it.
  3. Set up a cron job (GitHub Actions) to run daily and commit the updated file.
  4. Connect the repo to GitHub Pages and add Adsense or Mediavine.

### 2. Automated Keyword Tracking Spreadsheet
Many small SEO agencies and content teams pay for rank-tracking tools, but the entry-level prices can be steep for solo operators. I built a simple Automator/Shortcuts workflow (on macOS) or Power Automate flow (on Windows) that checks search rankings for a predefined list of keywords once a day and appends the results to a Google Sheet.

- **Tool stack:** Power Automate (or macOS Automator), Google Sheets API, SEMrush/Ahrefs API (or a free-tier alternative).
- **Numbers:** I track 25 keywords. The flow runs at 7 AM daily, takes about 2 minutes, and the sheet has been accumulating data for over 18 months. I offer a “done-for-you” version to clients for $25/month, covering the cost of the automation and my time.
- **Steps:** 
  1. Compile a list of low-competition, high-intent keywords relevant to a niche.
  2. Set up a free-tier API account or use a tool with export capabilities.
  3. Build a flow that logs rank, URL, and date into a Google Sheet.
  4. Share the sheet with clients or use it to inform your own content strategy.

### 3. RSS-to-Newsletter Bridge
There’s a steady demand for niche newsletters, but content creation is time-consuming. I set up a system that pulls the latest 5 articles from 10 RSS feeds in a specific niche, uses an LLM prompt to summarize each into 2–3 sentences, and sends a ready-to-go email via ConvertKit every Friday.

- **Tool stack:** Zapier (or Make.com), Feedly RSS integration, OpenAI API (gpt-3.5-turbo for cost efficiency), ConvertKit.
- **Numbers:** The feed has 10 sources, the prompt processes 10 articles in under 30 seconds, and the newsletter sends to a list of ~400 subscribers. Open rates sit around 38%, which is solid for a niche
