# Automation merch quote

## Automation Merch Quote

I built a repeatable workflow to generate ready‑to‑post Pinterest design pins for merchandise quotes. The system runs entirely from a Google Sheet, a Zapier automation, and a Photoshop template, delivering a polished image in seconds.

**Step 1 – Set up the data source**  
I created a Google Sheet with three columns:  
1. *Quote text* – the exact wording you want on the pin.  
2. *Product type* – “t‑shirt”, “mug”, or “poster”.  
3. *Color code* – hex value for the background or accent.  

Each row represents a single quote‑product combination. I keep the sheet open‑ended; adding a new row automatically adds a new pin.

**Step 2 – Design the Photoshop template**  
In Photoshop I built a 1080 × 1080 px canvas at 300 dpi, the standard size for Pinterest. The template includes:  
- A text placeholder for the quote (Montserrat Bold, 60 pt).  
- A shape layer for the background color (filled with the hex code).  
- A logo placeholder (optional) positioned in the lower‑right corner.  

I saved the file as “MerchQuoteTemplate.psd” and placed it in a cloud‑synced folder.

**Step 3 – Automate the rendering**  
Zapier watches the Google Sheet for new rows. When a row is added, the Zap performs these actions:  

1. **Download the PSD** from the cloud folder.  
2. **Populate the text layer** using Photoshop’s “automation” feature (via a small Python script run through the Photoshop “Execute Script” action). The script reads the quote text and writes it into the text layer.  
3. **Apply the color code** by swapping the background shape’s fill via the same script.  
4. **Export** the completed file as a PNG named “Quote_<row‑id>.png”.  
5. **Upload** the PNG to a designated Pinterest board using the Pinterest API.

The entire chain runs in under 30 seconds per row, allowing me to produce dozens of pins each hour without manual intervention.

**Step 4 – Schedule and publish**  
After the Zap finishes, I use a simple Buffer integration to queue the PNG for posting at a consistent interval. Because the workflow is independent of any calendar, the pins can be published whenever the sheet is updated, making the process truly timeless.

**Concrete numbers & tools**  

- Photoshop template: 1080 × 1080 px, 300 dpi, 5 layers.  
- Python script: 15 lines, uses `pyps` library to manipulate PSD layers.  
- Zapier: 3 tasks (Google Sheets trigger, Photoshop action, Pinterest upload).  
- Output: 1 PNG per row, 2 MB average file size.  
- Throughput: 20 pins per hour on a standard laptop.

**Limitation**  
The automated system cannot assess subjective visual balance. If a quote is long, the text may overflow the safe zone, requiring a manual tweak of the Photoshop template or a shorter wording. This trade‑off means I still need to review a small percentage of outputs for aesthetic perfection.
