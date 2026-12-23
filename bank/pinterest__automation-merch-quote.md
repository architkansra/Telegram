# Automation merch quote

# How I Automated Merch Quote Collection and Stopped Wasting 6 Hours a Week

I sell print-on-demand products through three suppliers, and for a long time my sourcing workflow was embarrassing. Every time a client asked for a new product — a hoodie, a mug, a sticker pack — I would open five tabs, fill out five quote forms, wait two days, and then compare the numbers in a spreadsheet. Six hours a week minimum. Sometimes more when a supplier changed their pricing page layout and I had to re-learn where everything was.

So I built a small automation that gathers merch quotes for me. It is not glamorous. It is not a SaaS product. It is a Python script plus a Google Sheet, and it saves me those six hours every single week. Here is exactly how it works.

## The Problem With Manual Merch Quoting

Merch pricing is inconsistent. Supplier A charges $8.40 per unit for a Gildan 5000 tee at 24 pieces but drops to $7.10 at 48. Supplier B starts higher at $9.00 but includes free shipping at 36 units. Supplier C has the best blank price but a $45 setup fee for multi-color prints. None of these numbers live in one place, and none of the suppliers offer a clean API.

The real cost was not the time itself. It was the quote comparison bottleneck. I would get three quotes back on different days, forget which was which, and sometimes order from the wrong supplier because I misread a cell. Two bad orders cost me more than the automation ever did.

## What I Built

The core is a Python script using `requests` and `BeautifulSoup` to scrape public pricing pages from the three suppliers I use most. Where scraping fails — and it fails often because pricing pages change — I added a manual fallback that emails me a form to fill in. The script runs on a cron job every Monday at 6 AM local time.

The output lands in a Google Sheet via the `gspread` library. Each row is a product type, and columns are supplier, unit price at 24 units, unit price at 48 units, setup fee, shipping estimate, and a calculated "total landed cost at 24 units" column. That last column is the number I actually care about.

## The Step-by-Step Build

**Step 1: Map the pricing pages.** I spent one afternoon documenting the URL structure for each supplier. Supplier A has clean parameterized URLs like `supplierA.com/pricing?product=hoodie&color=black`. Supplier B requires a POST form. Supplier C has a PDF price list that updates quarterly, which I download and parse with `pdfplumber`.

**Step 2: Write the scrapers.** Each supplier gets its own function. They all return a standardized dictionary: `{"supplier": name, "product": type, "qty_24": price, "qty_48": price, "setup": fee, "shipping": estimate}`. Standardizing the output early saved me from rewriting everything when I added a fourth supplier later.

**Step 3: Add error handling that is brutally honest.** If a scraper fails, it does not silently skip. It writes a row that says `SCRAPE FAILED - CHECK MANUALLY` and highlights the cell red using `gspread`'s formatting API. This is important. A silent failure would have me ordering based on stale prices.

**Step 4: Calculate landed cost.** A simple formula in the sheet: `(unit price * quantity) + setup fee + shipping estimate`, divided by quantity for per-unit landed cost. I compare per-unit landed cost, not headline price, because that is what actually hits my margin.

**Step 5: Add a notification.** When the script finishes, it sends me a Telegram message via a bot with a summary: how many products updated, how many failed, and which supplier had the biggest price change versus last week. The Telegram part took 20 minutes to set up and is the feature I use most.

## The Numbers

Before automation: roughly 6 hours per week across quoting and comparison, plus occasional wrong orders. After: about 45 minutes per week reviewing the sheet and handling the two or three scrape failures that happen each run. That is a recovery of about 5 hours and 15 minutes weekly, which at my billing rate is worth roughly $260 a week. The script took me about 14 hours to build initially and maybe 3 hours total in maintenance across the following months.

## One Honest Limitation

The scrapers break. Not sometimes. Regularly. Suppliers redesign pages, change class names, and move pricing behind JavaScript-rendered components that `BeautifulSoup` cannot see. My Supplier B scraper breaks on average once every six weeks. When it does, I fall back to the manual form. I have considered moving everything to a headless browser with Playwright, and for Supplier B I eventually did. That added complexity and doubled the maintenance surface area. The trade-off is real: automation saves time, but it also creates a new category of work called "keeping the automation alive." For two of my three suppliers, simple scraping is fine. For Supplier B, Playwright was worth it. For a fourth supplier I evaluated, the pricing page was so JavaScript-heavy and so frequently changed that I concluded manual quoting was actually cheaper than automating it. Knowing when not to automate is part of the skill.

## What I Would Tell Someone Starting

Start with one supplier and one product type. Get that working end to end before adding anything else. Use `gspread` and a Google Sheet as your database — it is ugly but you can see and edit it, which matters when a scraper misreads a price and you need to catch it. Write your error handling first, not last, because the failures are where the real time goes. And accept that some suppliers are not worth automating at all.]]<|start|>tool_calls_section_begin|><|tool_calls_section_end|>
