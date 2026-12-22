# Automation merch quote

# How I Automate Merch Quote Generation for Pinterest Pins  

I run a small print‑on‑demand shop that feeds a steady stream of quote‑based designs to Pinterest. Over the past few months I built a hands‑off pipeline that turns a raw text list into ready‑to‑publish pins without me touching a design tool after the initial setup. Below is the exact workflow, the tools I use, the numbers that matter, and the one trade‑off I still live with.

## 1. Source the quotes  

| Step | Tool | Details |
|------|------|---------|
| 1.1 | Google Sheets | A single sheet called **Quotes** with columns: `ID`, `Text`, `Author`, `Category`, `Status`. |
| 1.2 | Apps Script | A tiny script runs nightly, pulls 200 new lines from a public domain API (e.g., Quotable), deduplicates against existing `ID`s, and writes them in with `Status = "new"`. |
| 1.3 | Filter | I keep only rows where `Category` matches my niche (motivation, productivity, creativity). That usually leaves ~120 usable quotes per run. |

**Result:** ~120 fresh, niche‑aligned quotes every 24 hours, zero manual copy‑pasting.

## 2. Generate design assets  

| Step | Tool | Details |
|------|------|---------|
| 2.1 | Canva API (Enterprise) | I created a master template (1080 × 1500 px) with placeholders for `{{quote}}`, `{{author}}`, and a background image slot. |
| 2.2 | Zapier (or Make) | A Zap watches the Google Sheet for rows where `Status = "new"`. For each row it: <br>• Calls the Canva **Create Design** endpoint, injecting the quote and author. <br>• Pulls a royalty‑free background from Unsplash via its API (search term = `Category`). <br>• Exports the finished design as a PNG (300 dpi). |
| 2.3 | Google Drive | The PNG lands in a folder **/Pins/Ready** named `{{ID}}.png`. |
| 2.4 | Update Sheet | The Zap flips `Status` to `"designed"` and writes the Drive file URL into a new column `DesignURL`. |

**Throughput:** The Zap processes ~30 quotes per minute (Canva’s rate limit is 60 requests/min). A full batch of 120 finishes in under 5 minutes.

## 3. Create Pinterest pins automatically  

| Step | Tool | Details |
|------|------|---------|
| 3.1 | Pinterest Developer API (v5) | I registered an app, got an access token with `boards:write` and `pins:write` scopes. |
| 3.2 | Python script (scheduled via GitHub Actions) | Runs every 6 hours, reads the sheet for rows with `Status = "designed"` and `PinterestURL` empty. For each row it: <br>• Uploads the PNG via the **media** endpoint (max 10 MB, my files are ~2 MB). <br>• Creates a pin on the board **“Quote Merch”** with title = `{{quote}} – {{author}}`, description = a static CTA + 3 niche hashtags. <br>• Writes the returned pin URL back to the sheet (`PinterestURL`) and sets `Status = "pinned"`. |
| 3.3 | Error handling | If the API returns 429 (rate limit) the script backs off 60 seconds and retries up to 3 times. Failed rows stay `"designed"` for the next run. |

**Numbers:**  
- Media upload succeeds 98 % of the time.  
- Pin creation averages 1.2 seconds per pin.  
- A full batch of 120 pins is live within ~3 minutes of script start.

## 4. Sync to the merch platform  

| Step | Tool | Details |
|------|------|---------|
| 4.1 | Printful API | I have a product template (unisex tee, 100 % cotton) with a printable area that matches the 1080 × 1500 px design. |
| 4.2 | Same Python script (extended) | After a successful pin, the script calls **Create Sync Variant** on Printful, passing the `DesignURL`. It sets the retail price to $24.99 (cost $12.35 + $2.00 shipping buffer). |
| 4.3 | Inventory check | Printful returns a `variant_id`; I store it in the sheet column `PrintfulID`. |

**Result:** Every pinned quote instantly becomes a purchasable product. No manual product creation.

## 5. Monitoring & maintenance  

- **Google Data Studio dashboard** pulls the sheet and shows: new quotes, designed, pinned, synced, and any rows stuck in `"error"`.  
- **Alerting:** A simple Apps Script emails me if >5 rows stay in `"error"` for more than 12 hours.  
- **Quarterly audit:** I manually review 20 random pins for brand voice, typo‑free copy, and correct product mapping.

## The honest limitation  

**Canva’s API does not expose font‑weight or line‑height controls for text boxes.** My template uses a single preset style, so every quote looks identical in typography. If a quote is unusually long, it sometimes wraps awkwardly and I have to catch it in the quarterly audit
