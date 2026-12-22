# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I used to spend three hours hand-placing text on every shirt design. Now the same batch takes forty minutes. The difference isn't magic — it's a pipeline I built in Make (formerly Integromat) that pulls quotes from a Google Sheet, feeds them into a Canva template via API, and drops finished PNGs into a Dropbox folder my VA uploads to Merch by Amazon and Redbubble.

## The Stack That Actually Works

**Data layer:** Google Sheets with four columns — `quote`, `author`, `niche_tag`, `status`. I keep 2,000+ rows curated from public domain sources, stochastic parrot outputs I've filtered, and the occasional original line. The `niche_tag` column (values like `stoicism`, `lifting`, `dev_humor`, `nurse_life`) drives template selection downstream.

**Design layer:** One Canva Pro account, twelve templates. Each template is 4500×5400 px at 300 DPI — Merch by Amazon's sweet spot. Templates use two text boxes max: `{{quote}}` and `{{author}}`. Font pairs are locked: `Anton` + `Libre Baskerville` for stoicism, `Bebas Neue` + `Nunito` for lifting, `Space Mono` + `IBM Plex Sans` for dev humor. No manual font picking per design.

**Automation layer:** Make scenario triggered by Sheet row status = `ready`. Steps:

1. Read row → extract quote, author, niche_tag
2. HTTP call to Canva API: `POST /designs/from-template` with template_id mapped from niche_tag, payload = `{quote, author}`
3. Wait for Canva export job (poll every 10s, max 60s)
4. Download PNG → upload to Dropbox `/merch-output/{{niche_tag}}/{{row_id}}.png`
5. Update Sheet row status = `rendered`

**Upload layer:** My VA uses a simple Python script (selenium + undetected-chromedriver) that watches the Dropbox folder, logs into each POD platform, and bulk-uploads with pre-filled titles/tags from a lookup table keyed to niche_tag. She processes ~300 designs/hour this way.

## Numbers That Matter

| Metric | Before Automation | After |
|--------|------------------|-------|
| Designs/day | 15–20 | 180–220 |
| Time/design | 9 min | 11 sec (machine) + 12 sec (VA upload) |
| Rejection rate (Merch) | 8% (text cutoff, DPI) | 1.2% |
| Monthly gross (3 platforms) | $1,400 | $6,800 |

The rejection rate dropped because the Canva templates are *validated* — I ran 500 test exports through Merch's preview checker once, fixed every safe-zone violation, and locked the templates. No more "text too close to edge" surprises.

## The One Trade-Off I Accept

**You lose serendipity.** Hand-designing forces you to *see* each quote — you spot the one that needs a line break, the one that works better curved, the one that demands a hand-drawn underline. Automation treats every quote as interchangeable data. My workaround: once a quarter I pull 100 random rendered designs, open them in Photoshop, and manually tweak the 12–15 that feel "off." Those 12–15 consistently become top-20 sellers that quarter. The other 85%? They sell fine at volume. I've accepted that 15% of my catalog carries 60% of revenue, and the automation handles the long tail.

## If You're Starting Today

1. **Don't build the Canva API integration from scratch.** Use the community Make template "Canva Design from Template" — it handles auth refresh and job polling. Cost: $0 if you're on Make's free tier (1,000 ops/mo covers ~800 designs).
2. **Start with 3 niches, 3 templates.** Not 12. Validate the pipeline end-to-end before scaling niches.
3. **Keep a "human review" column in your Sheet.** Flag rows where the quote length > 180 chars or contains em-dashes — those break auto-line-wrap in Canva. Fix manually or shorten.
4. **Test one POD platform first.** Merch by Amazon has the strictest specs. If your automated output passes Merch, it passes Redbubble, TeePublic, Spreadshirt without changes.

The pipeline isn't magic. It's a spreadsheet, twelve locked templates, a Make scenario, and a VA who knows when to step in. That's the whole system.
