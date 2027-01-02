# Automation merch quote

# Automation Merch Quote

I design merch quotes for Pinterest pins as part of an automated online‑earning system.  

I work in Canva Pro, set the canvas to 1080 × 1080 px, and choose Montserrat Bold for the headline and Lora Regular for the body copy. The color palette follows the brand palette: #2C3E50 for the main text, #ECF0F1 for the background, and #E74C3C for accent highlights.  

My design workflow follows three concrete steps. First, I copy a quote using the “Hook‑Benefit‑CTA” formula: a short attention‑grabbing phrase, a clear benefit statement, and a call‑to‑action that invites the viewer to click the link in the pin description. Second, I import a stock photo from Unsplash, crop it to a 1:1 ratio, and apply a subtle overlay with 15 % opacity to ensure text readability. Third, I align the text using the 12‑column grid, place the headline at the top third, the benefit in the middle, and the CTA at the bottom, then export the file as a PNG with a maximum file size of 500 KB.  

To automate the copy portion, I use a Google Sheet that stores a CSV of 200 pre‑written quotes. An Apps Script runs daily, pulls a random quote, fills the appropriate cells in the sheet, and triggers a Zapier webhook that creates a new Canva design from the pre‑made template. The script also writes the final PNG to a designated Dropbox folder, which is linked to Tailwind for scheduled publishing.  

When the design is ready, I upload the PNG to Tailwind, select the “Pin” board, add the appropriate hashtags (e.g., #motivation, #sidehustle), and set the pin to go live after the design review is complete. The entire process from quote selection to published pin takes under 10 minutes once the script is active.  

The main limitation I’ve encountered is the initial learning curve for the Apps Script; setting up the CSV, writing the script, and connecting Zapier required several hours of troubleshooting, which slowed the first few designs. However, after the setup, the automation saves an average of 4 hours per week compared with manual copy creation.
