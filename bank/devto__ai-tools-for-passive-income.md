# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Pay My Rent

I've been building small software products for eight years. For the first six, every dollar came from trading time for money—freelance contracts, consulting retainers, hourly rates. The model was simple: I show up, I code, I get paid. Stop showing up, the money stops too.

Then came late 2022. I was burning out on a contract for a fintech startup that kept moving the goalposts. Between sprint reviews, I started tinkering with Cursor and Claude—not as novelties, but as force multipliers for the parts of product building I hated most: boilerplate, regex, documentation, asset generation.

Three of those experiments now cover my rent in Lisbon. Here's exactly how they work, what they cost to run, where they break, and what I'm learning about where this all goes next.

---

## Stream 1: The PDF-to-Markdown Converter That Almost Didn't Launch

### The Problem That Wouldn't Leave Me Alone

Technical writers at a client's company kept complaining about the same thing: converting PDF specs into Markdown for their documentation site. Tables broke. Code blocks vanished. Scanned pages turned into garbage characters. They were copy-pasting and manually fixing for hours every week.

I built a quick internal tool in an afternoon. Ugly as sin, but it worked. The tech lead asked if they could pay for it instead of me billing hours to maintain it. That question—*can I pay for this instead of paying you*—changed how I thought about everything.

### What It Actually Does

Developers paste a PDF URL or upload a file. The app extracts text, preserves code blocks with syntax highlighting, converts tables to clean Markdown (including merged cells, which pdf-parse butchers), and outputs a `.md` file ready for VitePress, Docusaurus, or GitBook.

### The Stack (Boring on Purpose)

Next.js on Vercel, Supabase for auth and file storage, Stripe for billing. The extraction pipeline uses `pdf-parse` for text, a custom regex layer for structure, and a fallback OCR call to Google Cloud Vision for scanned pages.

### Where AI Actually Mattered

Cursor wrote 85% of the extraction logic. But here's the part nobody tells you: I didn't just "ask it to build it." I spent three hours documenting edge cases first—nested tables with inconsistent borders, Unicode math symbols that render as boxes, code blocks split across pages, PDFs generated from Word that embed fonts strangely.

I fed those cases to Cursor as a spec: *"Here are 12 failure modes. Generate regex patterns and fallback handlers for each. Return TypeScript with tests."*

What would've taken me two weekends took one evening. The first version handled 9 of 12 cases. I iterated on the other three over the next two days.

### The Numbers (14 Months In)

| Metric | Value |
|--------|-------|
| Monthly revenue | $340 |
| Subscribers | 68 at $5/month |
| Monthly churn | 3.2% |
| Monthly costs | $22 (Vercel Pro $20 + Supabase $2 + domain $0.50) |
| **Net/month** | **~$318** |
| Time to build | 11 hours over 4 days |
| First paying customer | Day 6 |

### Where It Breaks

- **Scanned PDFs with handwritten annotations**: OCR confidence drops below 60%, and I haven't built a human-in-the-loop review flow yet.
- **Enterprise procurement**: Three teams asked for SSO and invoicing. I said no—adding B2B features would triple the codebase and kill the margin.
- **Platform risk**: If Vercel or Supabase changes pricing, my margin evaporates. No moat here.

---

## Stream 2: 2,400 Isometric Illustrations for Notion Template Creators

### The Accident That Became a Product

I was building a Notion template for myself—a personal CRM with kanban, calendar, and database views. I wanted consistent isometric illustrations for each view type. Couldn't find a pack that covered all of them in one style. Hiring an illustrator for 50+ custom pieces would've cost $3,000+ and taken weeks.

So I opened Midjourney v6 and started prompting.

### The Prompt System That Made It Scale

Most people generate one image at a time. I built a **prompt taxonomy** instead: 47 validated prompts covering every component type (databases, kanban boards, calendars, widgets, charts, forms, timelines), each parameterized for style consistency—lighting angle, color palette, stroke weight, isometric projection angle.

Then a Python script (written by Claude in about 20 minutes) batched variations: light/dark mode, 4 brand colors, 3 sizes (512px, 1024px, 2048px), with/without drop shadows. **2,400 files in 3 hours.** Total Midjourney cost: ~$60 over two months.

### The Launch (And Why It Worked)

Listed on Gumroad at $29. No landing page, no email sequence, no ads. Just a tweet showing a grid of 50 assets with the caption: *"Made this for my own template. Figured other Notion creators might need it too."*

First sale: day 3. 39 sales over 14 months. Zero maintenance. Zero support tickets.

### The Numbers

| Metric | Value |
|--------|-------|
| Total revenue | $1,120 |
| Price | $29 one-time |
| Sales | 39 |
| Platform fees | Gumroad 10% + $0.30 |
| Midjourney cost | $60 (2 months) |
| **Net** | **~$980** |
| Time to build | 18 hours over a weekend |
| Ongoing maintenance | 0 hours |

### Where It Breaks

- **No recurring revenue**: Every month starts at $0. This is a feature, not a bug—it fits my "zero maintenance" filter—but it means this stream can't be relied on for rent.
- **Style drift**: Midjourney v7 changed the default aesthetic. If I need to expand the pack, I'll have to re-engineer the prompt system for the new model.
- **Market saturation**: Notion's template marketplace added
