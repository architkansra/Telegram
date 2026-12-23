# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I've been running a print-on-demand side hustle for three years now. The first six months, I designed every quote graphic by hand in Canva — hunting fonts, aligning text, exporting PNGs, uploading to five different platforms. It took me 45 minutes per design. At 20 designs a week, that was 15 hours just on production.

Then I built a system that cut it to 8 minutes per design. Here's exactly how.

## The Stack That Actually Works

**Airtable** — my quote database. Columns: Quote Text, Author, Niche (stoicism, gym, coding, parenting), Tone (gritty, witty, gentle), Status (draft, approved, published), Platform Tags (Etsy, Redbubble, Merch, Teepublic, Spreadshirt). I have 2,400 quotes in there now.

**Google Apps Script** — pulls approved quotes from Airtable via API, feeds them into a template.

**Canva API** (the unofficial one maintained by the community, not Canva's official enterprise-only API) — applies the quote to one of 12 master templates I built. Each template has locked brand elements: logo placement, font pairings, color palette per niche. The script only swaps the quote text and author line.

**Python + Pillow** — fallback for platforms that need specific dimensions Canva's API chokes on (looking at you, Merch by Amazon's 4500x5400 requirement).

**Zapier** — pushes finished files to Google Drive, organized by niche/platform/date. Also triggers the listing draft creation on each platform via their APIs where available, or CSV bulk upload where not.

## The Template Logic

I don't use one template for everything. Stoicism quotes get serif headers, generous whitespace, muted earth tones. Gym quotes get bold condensed sans-serif, high contrast, diagonal text paths. Coding quotes get monospace, terminal-green accents, subtle syntax highlighting Easter eggs.

Each template has three locked text boxes: Quote (max 180 chars), Author (max 40 chars), Hashtag line (auto-generated from niche tags). The script calculates font size dynamically — longest quote in the batch sets the size for that entire run so everything stays consistent.

## The Numbers

- 12 master templates
- 2,400 quotes in rotation
- 5 platforms
- 8 minutes from "approve in Airtable" to "draft listings ready on all platforms"
- ~$40/month in tool costs (Airtable Pro, Zapier, Canva Pro, server for the Python worker)
- 3-4 hours/week maintenance (adding quotes, tweaking templates, fixing API breaks)

## The Honest Trade-off

The system produces *competent* designs. Not *great* ones. The top 15% of my revenue still comes from the 200 designs I hand-crafted for specific micro-niches — "retired nurse humor," "embedded systems engineer inside jokes," "left-handed guitarist struggles." Automation handles the long tail. The spikes need human fingers.

If you're starting today, do 50 by hand first. Learn what sells in your niches. *Then* automate the pattern. Automating garbage just gives you more garbage faster.
