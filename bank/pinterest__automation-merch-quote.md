# Automation merch quote

# How I Automate Merch Quote Generation for My Print‑On‑Demand Store  

When I first started selling custom apparel, every quote meant opening a spreadsheet, copying product IDs, manually calculating base cost, shipping, and markup, then emailing the customer. A single quote took me roughly five minutes. At a volume of 150 quotes a month that added up to more than twelve hours of repetitive work—time I could spend designing or marketing.

## The stack I settled on  

| Tool | Role | Why it fits |
|------|------|-------------|
| **Google Forms** | Front‑end intake | Free, no code, easy to embed on a site or share via link |
| **Airtable** | Central data hub | Grid view for quick review, built‑in formulas, API access |
| **Make (formerly Integromat)** | Orchestration | Visual scenario builder, handles multi‑step API calls, error handling |
| **Printful API** | Real‑time pricing | Returns base price, printing cost, and shipping for any variant |
| **Gmail (or SendGrid)** | Delivery | Sends a polished quote email with a “Approve” link |

All of these services have generous free tiers that cover the volume I run (≈200 quotes/month).  

## Step‑by‑step flow  

1. **Customer submits a request** – The form asks for product type (t‑shirt, hoodie, mug), size, color, quantity, and any custom artwork file upload.  
2. **Form response lands in Airtable** – A “Quotes” base receives a new record. A formula field concatenates the variant SKU (e.g., `BELLA_CANVAS_3001|M|Black`).  
3. **Make scenario triggers** – On “New Record” in the Quotes table, Make calls the Printful **/sync/variant** endpoint with the SKU and quantity.  
4. **Printful returns cost breakdown** – The response includes `base_price`, `print_price`, `shipping_price`. Make stores each component back into the Airtable record.  
5. **Markup calculation** – An Airtable formula adds my 30 % markup and rounds to the nearest 0.05 USD.  
6. **Quote email assembled** – Make uses a templated HTML email (stored in a Google Doc) that pulls the final price, product mock‑up URL, and a unique “Approve” link (a simple Airtable form pre‑filled with the record ID).  
7. **Email sent** – The Gmail module fires the message to the customer’s address captured in step 1.  

From form submit to inbox delivery the whole chain finishes in **under 30 seconds**. I’ve measured it repeatedly with Make’s execution logs; the longest step is the Printful API call, which averages 1.2 seconds.

## One honest trade‑off  

The automation relies on Printful’s public variant list. If a customer requests a product or color that isn’t in the catalog (e.g., a limited‑edition fabric), the API returns a 404 and the scenario errors out. I handle this by routing failed runs to a “Manual Review” view in Airtable, but it means **≈3 % of quotes still need a human touch**. The alternative—maintaining a custom product database—would add maintenance overhead that outweighs the occasional manual intervention.

## What you need to replicate it  

| Item | Minimum plan | Approx. monthly cost |
|------|--------------|----------------------|
| Google Forms | Free | $0 |
| Airtable (Pro) | 5 k records, 20 GB attachments | $20 |
| Make (Core) | 10 k operations | $9 |
| Printful API | Free (account required) | $0 |
| Gmail / SendGrid | Free tier (100 emails/day) | $0 |

Total **≈ $29/month** for a system that saves me >10 hours each month.  

If you’re comfortable with a visual workflow builder and a few API calls, the same pattern works for any print‑on‑demand provider that exposes pricing endpoints (Printify, Gooten, etc.). Just swap the API module and adjust the SKU format.  

---  

**Bottom line:** Automating merch quotes turns a repetitive, error‑prone task into a reliable, sub‑minute process. The only real friction is the occasional out‑of‑catalog request, which you can catch with a simple manual‑review bucket. Once the scenario is live, you’ll wonder why you ever typed those numbers by hand.
