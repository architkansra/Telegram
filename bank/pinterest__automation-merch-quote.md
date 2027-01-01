# Automation merch quote

# How I Automate Merch Quote Generation for 200+ Designs a Month

I used to spend three hours every Sunday manually typing quotes into Canva templates. Copy quote, paste, adjust font size, center, export, rename file, upload to Merch by Amazon, repeat. By design forty my wrists hurt and I'd missed two obvious typos that went live.

Now the same batch takes forty minutes while I make coffee.

## The Stack That Replaced My Sunday Afternoons

**Airtable** holds the master list: column A for the quote text, B for niche tag, C for font pairing, D for color scheme, E for status (draft/ready/uploaded). I keep 500+ quotes in there, tagged by audience — "stoic gym," "nurse humor," "introvert pride," "dog mom." Each tag maps to a tested font/color combo that converts for that niche.

**Make (formerly Integromat)** watches the "ready" status. When I flip a row, the scenario fires:
1. Pulls quote text and tag
2. Looks up the font pairing and hex codes from a config table
3. Calls **Bannerbear** API with a template ID matched to the tag
4. Receives back a 4500×5400 PNG at 300 DPI
5. Names file `SKU-tag-quote-first-four-words.png`
6. Drops to a Google Drive folder watched by my uploader script
7. Updates Airtable status to "generated" with the file link

Bannerbear costs $49/month for 5,000 images. I burn through maybe 2,200. The API handles text wrapping, line breaks, and scaling automatically — no more manual font-size tweaking when a quote runs long.

## The Template System That Prevents Bad Output

I built twelve Bannerbear templates, one per niche tag. Each locks:
- Safe zone margins (0.375″ bleed, 0.5″ text safe)
- Max character count per line before auto-shrink kicks in
- Font weight hierarchy: quote body at 700, attribution at 400
- Color palette locked to three hex values per niche

The stoic gym template uses Anton Regular / Anton Light in #1A1A2E, #E94560, #FFFFFF. Nurse humor uses Nunito Bold / Nunito Regular in #2C3E50, #E74C3C, #ECF0F1. I tested each combo across fifty live listings before locking it down.

When a quote exceeds the template's character threshold, Bannerbear returns an error webhook. Make catches it, flags the Airtable row "review — text overflow," and I rewrite or split the quote. Happens maybe twice per hundred.

## The Uploader That Talks to Merch by Amazon

A separate Python script (scheduled via cron on a $5 DigitalOcean droplet) watches the Drive folder. For each new PNG:
1. Reads filename for SKU and tag
2. Logs into Merch via Selenium — headless Chrome, 2FA handled by TOTP secret in env vars
3. Fills title: `"{Quote first 8 words} | {Niche} Quote Tee"`
4. Fills bullets from a niche-specific template (five bullets, keyword-researched)
5. Sets price at $19.99 (my tested sweet spot)
6. Submits, captures the ASIN, writes back to Airtable

The script retries failed uploads three times with exponential backoff. Last month it caught eleven session timeouts and recovered all of them.

## Numbers That Matter

- **Setup time:** Two weekends (sixteen hours total)
- **Monthly maintenance:** Forty minutes checking error logs, adding new quotes to Airtable
- **Cost:** $49 Bannerbear + $5 droplet + $0 Make (free tier covers 10k ops)
- **Output:** 200–250 unique designs/month consistently
- **Error rate:** 1.2% (mostly text overflow, fixed in under a minute each)

## The Honest Trade-off

**You lose per-design creative control.** Every "stoic gym" quote looks like every other stoic gym quote — same font, same layout, same color rhythm. That's the point: consistency builds brand recognition. But if you need a specific quote to break the template — hand-lettered, custom illustration, asymmetric layout — this system fights you. I still do those manually. Maybe five a month.

The automation handles the volume that pays rent. The manual work handles the experiments that might scale.
