# Automation side hustles

"  

# Automation Side Hustles  

I have built a small automation side hustle that runs in the background while I focus on my main work. The core of the business is creating custom workflows that replace repetitive manual tasks for clients such as small e‑commerce shops, real‑estate agents, and freelance marketers.  

**How I structure the offering**  
1. **Discovery** – I ask the client to describe a daily chore that consumes at least an hour. Typical examples are “adding every new order to a spreadsheet,” “pulling property listings from a public site,” or “sending a reminder email when a form is submitted.”  
2. **Mapping** – I sketch the steps on paper, then translate the flow into a Make (formerly Integromat) scenario. I use the visual editor to place a “Watch Rows” module for Google Sheets, a “Webhook” trigger for a client‑provided URL, and an “HTTP Request” action to call an API.  
3. **Building** – For data‑heavy tasks I write a short Python script (Python 3.11, requests, pandas, BeautifulSoup) that extracts the needed information, stores it in an Airtable base, and returns a JSON payload. I package the script as a Docker container and host it on a free tier of Render, which gives me a stable endpoint.  
4. **Testing** – I run the scenario with a handful of sample records, verify that the output matches the client’s expectations, and add error‑handling modules (e.g., “Iterator” for pagination, “Conditional” for branch logic).  
5. **Delivery** – I share a read‑only link to the Make scenario, provide a one‑page PDF that explains how to adjust the variables, and send the client a short video walkthrough (recorded with OBS).  

**Pricing and volume**  
I charge a flat fee of $75 for a basic workflow that handles up to 100 records per run. For more complex setups that involve multiple APIs or custom data cleaning, I add $25 per additional module. In a typical cycle I complete eight basic workflows and three extended ones, which brings in roughly $600.  

**Tools I rely on**  
- **Make** for visual automation (no‑code)  
- **Python 3.11** with requests, pandas, BeautifulSoup for custom scraping and cleaning  
- **Airtable** as a lightweight database that clients can query via API  
- **Render** (free tier) to host Docker containers for Python scripts  
- **Google Sheets** and **Zapier** for clients who prefer those platforms  

**One honest limitation**  
The trade‑off is ongoing maintenance: if the source website changes its HTML structure or the API endpoint returns a different response format, the bot breaks and I must spend additional hours updating the selector or parsing logic. This means the income stream is not completely passive, and each client may require periodic check‑ins.  

Overall, the side hustle lets me turn a few hours of initial setup into a steady stream of earnings, and the concrete steps and tools above give a clear blueprint for anyone looking to start a similar automation‑focused gig.
