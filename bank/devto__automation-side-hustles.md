# Automation side hustles

# Automation Side Hustles

I launched my first automation side hustle by identifying a repetitive task in my freelance graphic design workflow: manually exporting client assets from Adobe Illustrator to multiple file formats and uploading them to a cloud storage folder. The process consumed roughly eight hours each week, and the monotony ate into billable time.

To replace the manual steps, I chose a Python script that uses the `pyautogui` library for screen interaction and the `os` module for file handling. The script performs the following steps:

1. Opens Adobe Illustrator and loads the latest project file.
2. Exports the artboard as a PNG, a PDF, and an SVG using built‑in commands.
3. Moves the generated files into a designated Dropbox folder.
4. Sends a confirmation email via the `smtplib` library.

I set the script to run on a scheduled Windows Task at 9 am each weekday, which eliminated the need for manual intervention. Within the first two weeks, the automation saved approximately eight hours of work per week, allowing me to reallocate that time to higher‑value client projects. I priced the service at $15 per hour of saved labor, which translated to an additional $120 in monthly revenue.

A second side hustle I built involved automating social media posting for small businesses. I used the Make (formerly Integromat) visual workflow engine to connect a Google Sheet containing post copy and image URLs to the Twitter API and the Instagram Graph API. The workflow includes:

- Pulling new rows from the sheet every hour.
- Uploading the image to a temporary storage bucket.
- Posting the content with the provided caption.
- Logging the result back to the sheet.

The Make scenario reduces the time spent on posting from two hours per week to under fifteen minutes, and I charge a flat fee of $200 per month for each client’s automation. After three clients, the total monthly income from this side hustle reached $600.

A third option I explored is creating a low‑code RPA bot with UiPath StudioX for e‑commerce sellers who need to sync product inventory from their Shopify store to a Amazon Seller Central spreadsheet. The bot reads the Shopify API, extracts SKU, price, and stock quantity, and updates the spreadsheet via the Google Sheets API. I set the bot to run every four hours, which prevents stock‑out situations and saves the seller about four hours of manual data entry per week. I bill $25 per hour of saved labor, resulting in $150 of extra monthly earnings per client.

**Limitation and trade‑off**  
The primary trade‑off is the need for ongoing maintenance. Automation scripts rely on the stability of the user interfaces or APIs they interact with; changes in website layouts, API version updates, or authentication token expirations can cause the bot to fail. Each failure requires debugging and updating the workflow, which can consume several hours before the automation is reliable again. This maintenance overhead must be factored into pricing and client expectations.

Overall, automation side hustles offer a clear path to turn repetitive digital tasks into recurring revenue streams. By selecting a well‑defined repetitive process, choosing the appropriate toolset, and building a robust workflow, a practitioner can generate consistent supplemental income while freeing up time for higher‑value activities. The key is to balance the initial development effort with the ongoing maintenance required to keep the automation running smoothly.
