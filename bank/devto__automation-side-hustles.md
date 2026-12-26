# Automation side hustles

# Automation Side Hustles

I discovered automation side hustles while looking for ways to turn repetitive tasks into income. The first project I built was a Python script that pulls weekly SEO data from Google Analytics, formats it into a PDF using ReportLab, and emails it to a small agency via SendGrid. I scheduled the script with GitHub Actions to run every Monday at 02:00 UTC, which costs $0 because the free tier covers the required minutes.

To trigger the script, I used Zapier: a Google Sheet row entry creates a Zap that runs the script via a webhook. The Zap costs $19.99 per month, and each PDF is billed at $15. With 50 PDFs generated per week, the gross revenue is $750 weekly, or about $3,000 monthly. After subtracting the Zapier fee and a small cost for a domain and SSL certificate (roughly $10 per month), the net profit sits around $2,970 per month.

**Step‑by‑step outline**

1. **Identify a niche** – I chose weekly SEO reports because the data is readily available and agencies need regular updates.  
2. **Gather tools** – Google Analytics API, Python, ReportLab, SendGrid, Zapier, a Google Sheet for triggers, and a free GitHub account.  
3. **Write the script** – The Python code authenticates with the Analytics API, pulls the required metrics, builds a PDF layout, and sends the file via SendGrid’s API.  
4. **Set up automation** – In Zapier, create a “New Row in Google Sheet” trigger, add a “Webhooks by Zapier” action that POSTs to the GitHub Actions endpoint, and configure the workflow to run on a schedule.  
5. **Price and invoice** – I use Stripe to collect $15 per PDF. The Stripe fee is 2.9 % + $0.30 per transaction, which is factored into the pricing.  
6. **Monitor and iterate** – I check the GitHub Actions logs each week; if a metric endpoint changes, I update the script and redeploy.

**Honest limitation**

The main trade‑off is maintenance. When Google updates its API, the script can break, requiring me to debug and redeploy. This occasional manual effort reduces the “set‑and‑forget” appeal, but it also keeps the system reliable and prevents stale data from reaching clients.

**Why it works**

Automation removes the time‑intensive manual step, letting a single script serve many clients without extra labor. The cost structure stays low because the primary tools have modest monthly fees, and the revenue scales with the number of PDFs generated. The side hustle fits into a few hours of weekly oversight, making it sustainable alongside a full‑time job.

I continue to explore other niches — such as automated invoice generation for freelancers using Airtable and Integromat — applying the same pattern: identify a repeatable task, write a small script, connect it through an automation platform, and price the output. The model remains timeless, and the only constant requirement is staying on top of API changes.
