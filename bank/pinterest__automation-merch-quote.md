# Automation merch quote

# Automating Merch Quote Generation for Print‑On‑Demand Stores  

I run a small print‑on‑demand shop that sells about 120 active designs across three marketplaces. Manually pulling a price quote for every new order used to eat 30‑45 minutes a day, so I built an automation that now handles the whole quote‑creation flow in under two minutes per batch.

## Tools I Use  

| Tool | Role in the pipeline |
|------|----------------------|
| **Airtable** | Master product catalog (SKU, design file, base cost, markup %). |
| **Make (formerly Integromat)** | Orchestrates the scenario, calls APIs, writes results back to Airtable. |
| **Printful API** | Returns real‑time production cost, shipping estimate, and tax for each variant. |
| **Google Sheets** | Temporary staging sheet for the final quote CSV that the fulfillment team downloads. |
| **Slack webhook** | Sends a one‑line notification when a batch finishes or errors out. |

All of these services have free tiers that cover my current volume; the only paid piece is the Printful “Business” plan, which unlocks the bulk‑quote endpoint.

## Step‑by‑Step Workflow  

1. **Trigger** – A Make scheduler fires every 15 minutes (configurable).  
2. **Fetch pending orders** – The scenario queries the “Orders” view in Airtable where `Quote Status = "Pending"`. Typically 40‑80 rows per run.  
3. **Build payload** – For each order I assemble a JSON object containing:  
   - `variant_id` (Printful SKU)  
   - `quantity`  
   - `address` (for shipping calc)  
   - `currency: "USD"`  
4. **Call Printful bulk‑quote** – One POST request sends up to 100 line items. The response includes `total_price`, `shipping`, `tax`, and `currency`.  
5. **Calculate retail price** – I apply my markup formula: `retail = (base_cost + shipping + tax) * (1 + markup_pct)`. Markup percentages live in Airtable per design (usually 1.45 × for tees, 1.60 × for hoodies).  
6. **Write back** – The scenario updates each Airtable record with `Quote Price`, `Quote Date`, and flips `Quote Status` to `"Ready"`.  
7. **Export CSV** – A final Make module writes the ready rows to a Google Sheet named “Quotes‑Ready”. The fulfillment team pulls this sheet once a day.  
8. **Notify** – A Slack message posts: “✅ 62 quotes generated – 0 errors”. If any API call fails, the message includes the error code and the offending SKU.

## Numbers That Matter  

| Metric | Value (steady state) |
|--------|----------------------|
| Orders per batch | 40‑80 |
| API calls per run | 1 (bulk endpoint) |
| Average scenario run time | 1 min 12 s |
| Airtable record updates per run | 40‑80 |
| Monthly quote volume | ~12 k |
| Cost of Printful Business plan | $49 / month |
| Time saved vs. manual | ~25 h / month |

## The Trade‑Off  

The Printful bulk‑quote endpoint caps at **100 line items per request** and enforces a **60‑requests‑per‑minute** rate limit. During a flash sale I once hit 180 pending orders; the scenario had to split the payload into two calls and wait 2 seconds between them, adding ~30 seconds to the run. If volume ever exceeds ~300 orders per 15‑minute window, I’ll need to either upgrade to a higher‑throughput Printful plan or move the quote step to a background worker that can queue requests.

## Final Tips  

- **Keep the markup table in Airtable** – changing a percentage instantly propagates to every future quote without touching code.  
- **Version your Make scenario** – duplicate before any structural change; the “Run once” button lets you test on a single record.  
- **Monitor the Slack error channel** – a single failed SKU can stall the whole batch if you don’t catch it early.  
- **Backup the Google Sheet weekly** – it’s the single source of truth for the fulfillment crew.

With this setup I’ve turned a repetitive, error‑prone task into a reliable, auditable pipeline that scales with the shop. The only thing I still watch closely is the Printful rate limit; everything else runs hands‑free.
