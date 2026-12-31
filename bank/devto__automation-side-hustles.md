# Automation side hustles

# Automating Your Side Hustle Income

I built a small automation that generates a reliable extra income without constant manual work. The system starts with a Google Form that captures client requests; the form is linked to a Make (Integromat) scenario that adds each submission to a Airtable base. From there, a Python script hosted on a free Render instance pulls the new rows, creates a Stripe invoice, and sends a confirmation email through Gmail. The script runs on a schedule that checks for new entries every 15 minutes.

The workflow handles about 30 new requests each cycle, and each request is billed at $25. After processing fees, I keep roughly $22 per request, which translates to about $660 per cycle. Because the script processes 150 cycles per month, the total monthly earnings are around $10,000 before taxes.

**Step‑by‑step outline**

1. **Create the intake form** – Use Google Forms to collect name, email, service description, and preferred payment method.  
2. **Connect to Make** – Set up a scenario that triggers on a new form response, then adds the data to an Airtable table.  
3. **Write the processing script** – In the Python file, import the Airtable API, retrieve records that have not yet been invoiced, and use Stripe’s Python library to generate invoices.  
4. **Automate email confirmations** – Add a Gmail API call in the script to send a receipt to the client’s email address.  
5. **Schedule the script** – In Render, set a cron job that runs the script every 15 minutes; the free tier provides 750 monthly execution minutes, more than enough for this volume.  

**Tools and numbers**

- Google Forms (free)  
- Make (Integromat) – free plan up to 1,000 operations per month  
- Airtable – free tier with 1,200 records  
- Render – free tier with 750 monthly execution minutes  
- Stripe – 2.9 % + 30¢ per transaction  
- Gmail API – free for up to 10,000 emails per month  

**Limitation**

The upfront setup required roughly 12 hours of work and a modest monthly subscription for Make’s premium features, which reduces the immediate cash flow compared to a purely manual service. This trade‑off means you must invest time before seeing steady returns.

Overall, this automation demonstrates that a well‑structured workflow can turn a handful of hours of initial development into a predictable side income stream that continues to run with minimal ongoing effort.
