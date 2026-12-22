# Automation merch quote

# Building an Automated Quote‑to‑Merch Pipeline

I run a small print‑on‑demand shop that sells motivational‑quote mugs, tees, and posters. The bottleneck used to be the manual step of turning a text quote into a printable design file and then creating a product variant in my fulfillment service. Below is the exact workflow I built to eliminate that hand‑off.

## 1. Source the quotes

| Tool | Why I chose it | Setup notes |
|------|----------------|-------------|
| Google Sheets | Free, collaborative, easy to version | One sheet named **Quotes** with columns: `ID`, `Text`, `Author`, `Category`, `Status` |
| Apps Script | Runs on the same Google account, no extra hosting | A simple `onEdit` trigger flags rows where `Status = "Ready"` |

The script writes the flagged rows to a JSON file in a private Google Cloud Storage bucket (cost ≈ $0.01 / GB/month). Each run processes up to 200 rows; the sheet typically holds 1,200 quotes at any time.

## 2. Generate design assets

1. **Canva API** – I created a reusable template (1080 × 1080 px) with placeholders for `{{quote}}` and `{{author}}`.  
2. **Node.js worker** (hosted on a $5/month DigitalOcean droplet) pulls the JSON, loops through each quote, and calls the Canva **Design Import** endpoint.  
3. The worker downloads the resulting PNG, renames it `quote-{ID}.png`, and uploads it to the same Cloud Storage bucket.

**Performance numbers**  
- Average API latency: 1.2 s per design.  
- 200 designs → ~4 min total wall‑clock time.  
- Cost per design (Canva API + bandwidth): ≈ $0.003.

## 3. Create product variants in Printful

Printful’s **Product Sync API** lets me push a new variant for each design without touching the dashboard.

```json
POST /store/products/{product_id}/variants
{
  "variant_id": 12345,
  "files": [{ "url": "https://storage.googleapis.com/…/quote-042.png" }],
  "retail_price": "24.99"
}
```

I reuse a single base product (e.g., “Unisex Cotton Tee”) and only swap the print file. The script batches 50 variants per request to stay under Printful’s 100‑requests‑per‑minute limit.

**Result** – 200 new variants appear in the store within 6 minutes of the quote sheet being updated.

## 4. Publish to Pinterest

A second Zapier‑style workflow (actually a custom **GitHub Action** that runs on a schedule) reads the same Cloud Storage bucket, builds a Pin payload, and posts via the Pinterest **Create Pin** endpoint.

- Pin title: “{quote} – {author}”  
- Pin description: “Grab this design on a tee, mug, or poster. #motivation #quotes”  
- Link: direct product URL from Printful (auto‑generated after variant creation).

The action runs every 30 minutes, posting up to 30 pins per run (Pinterest’s daily limit for a verified merchant account).

## 5. Close the loop

Back in the Google Sheet, the Apps Script flips `Status` from **Ready** → **Published** and timestamps the row (the timestamp is stored only for internal audit; it never appears in any public output).

## Honest limitation

The **Printful rate limit (100 requests/minute)** is the hard ceiling. When a batch exceeds 500 new quotes, the variant‑creation step spills into the next 30‑minute window, delaying Pinterest pins by up to an hour. I mitigate this by capping the sheet at 300 “Ready” rows per cycle, but a sudden surge (e.g., a viral quote list) still forces a manual pause.

---

### Quick checklist for replication

1. **Google Sheet** → `Quotes` tab, columns as above.  
2. **Apps Script** → `onEdit` → write flagged rows to JSON in Cloud Storage.  
3. **Node worker** → Canva API → PNG → Cloud Storage.  
4. **Printful sync script** → batch variant creation (≤50 per request).  
5. **GitHub Action** (or any scheduler) → Pinterest Create Pin API.  
6. **Apps Script** → update `Status` to `Published`.

All components run on free‑tier or low‑cost services; the total monthly spend stays under **$12** (droplet + storage + API calls). The pipeline has been stable for months and scales linearly with the number of quotes you feed it.
