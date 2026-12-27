# Automation merch quote

# Automation Merch Quote

I’ve built a repeatable workflow for generating accurate merch quotes that can be dropped straight into a Pinterest design pin. The system runs entirely in the cloud, so it stays functional long after the initial setup.

## Step‑by‑step process

1. **Collect product baseline data**  
   - I pull the base cost of each item from the supplier’s CSV file (e.g., a blank T‑shirt costs **$8.00**).  
   - I store the data in a Google Sheet with columns for *Item*, *Base Cost*, *Minimum Order Quantity*, and *Supplier SKU*.

2. **Define the pricing formula**  
   - Desired gross margin: **55 %**.  
   - Formula: `Final Price = Base Cost / (1 – Margin)`.  
   - In the sheet, I add a column `Price` with the equation `=C2/(1-0.55)` which returns **$17.33** for the $8 T‑shirt.

3. **Create a reusable quote template**  
   - I use Canva’s “Quote” template and link it to the Google Sheet via Zapier.  
   - When a new row is added, Zapier pushes the *Item*, *Base Cost*, *Price*, and a placeholder for the product image to Canva.  
   - Canva automatically fills the text fields, generating a ready‑to‑publish image in **under 30 seconds**.

4. **Export to Pinterest**  
   - The finished Canva design is saved as a PNG.  
   - I use the Pinterest API (via a simple Python script) to upload the image and add the quote text as the pin description.  
   - The script logs the *Pin ID* back into the Google Sheet for future reference.

5. **Validate and iterate**  
   - I run a quick sanity check: compare the calculated price against competitor listings to ensure it stays within the **$15‑$25** range typical for Pinterest shoppers.  
   - If the price drifts, I adjust the margin in the sheet and let the automation recalculate on the next run.

## Tools & Numbers at a Glance

| Tool | Purpose | Key Figure |
|------|---------|------------|
| Google Sheets | Central cost & margin database | 1 row per SKU |
| Zapier | Automates data transfer to Canva | < 1 min per quote |
| Canva | Design generation | 1‑click text fill |
| Python + Pinterest API | Pin upload & description injection | 2‑second API call |

## Honest limitation / trade‑off

The biggest trade‑off is **maintenance overhead**. The automation relies on up‑to‑date cost data from suppliers; if a supplier changes pricing, the sheet must be edited manually before the next quote runs. This adds a small manual step that can slow the system during rapid price changes, but it guarantees the margin stays accurate and prevents accidental loss margins.

By keeping the workflow tightly coupled to a single spreadsheet and using low‑code connectors, the process stays transparent and easy to audit, making it a reliable evergreen asset for any automated online‑earning system.
