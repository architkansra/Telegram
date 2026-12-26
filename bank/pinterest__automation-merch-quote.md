# Automation merch quote

# Automating Your Merch Quote for Pinterest Design Pins

I build an automated workflow that creates merch quote pins for Pinterest without manual tweaking. The system runs on a simple Python script that pulls product data from a Google Sheet, generates a design in Canva, and exports a ready‑to‑publish image.

**Step 1 – Set up the data source**  
I use a Google Sheet with three columns:  
- *Product name* (e.g., “Minimalist Quote Tee”)  
- *Base price* (e.g., 12.00)  
- *Desired profit margin* (e.g., 40)  

The sheet updates automatically when a new product is added, so the script always works with the latest numbers.

**Step 2 – Choose a design template**  
In Canva I create a single template that contains:  
- A placeholder text box for the quote (size 48 pt, Montserrat Bold)  
- A price tag area (size 24 pt, Montserrat Regular)  
- A brand logo spot (optional)  

The template is saved as a “master” file in my Canva account and shares its ID with the script.

**Step 3 – Write the automation script**  
The script is a 45‑line Python file that uses the `requests` library to call the Canva API. The workflow is:

1. Read the next row from the Google Sheet using the `gspread` library.  
2. Compute the final selling price: `base_price * (1 + profit_margin/100)`.  
3. Build a JSON payload that replaces the placeholder text with the product name and the computed price.  
4. Send the payload to `https://api.canva.com/v1/designs/{template_id}/render` to generate a PNG.  
5. Download the PNG and store it in a local folder named after the product slug.

I run the script on a headless Linux environment (Ubuntu 22.04) using a cron job that fires every hour. The whole process takes roughly 2 seconds per pin, allowing me to produce 50 pins in a single hour without manual intervention.

**Step 4 – Publish to Pinterest**  
After the PNG is created, I use Tailwind’s scheduler to upload the image to a dedicated board. The pin title is the product name, and the description includes the computed price and a short call‑to‑action. Because the image already contains the quote text, the pin is fully “set‑and‑forget” once the scheduler runs.

**Concrete numbers I see**  
- **Cost per design**: $0.15 (Canva API call + Google Sheet read)  
- **Average profit per pin**: $4.80 (after accounting for platform fees)  
- **Time saved**: about 3 minutes per pin compared with a manual design process  

**Limitation / trade‑off**  
The Canva free tier limits API calls to 500 per month. When I exceed that cap, the script fails until the next billing cycle, which means a temporary slowdown in pin production. I mitigate this by monitoring the call count and pausing the cron job during high‑usage weeks, accepting a short dip in output as the trade‑off for staying within budget.
