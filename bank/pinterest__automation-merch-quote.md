# Automation merch quote

## Crafting an Automation Merch Quote with a Self‑Running System

I built a workflow that pulls product details from a Google Sheet, formats them in a Canva template, and outputs a ready‑to‑post Pinterest pin.

**Data source** – A Google Sheet holds 1,200 SKU rows, each with product name, base price, and a hex color code for the brand palette.

**Template** – In Canva I use a single 1080 × 1080 px design that contains three text boxes (product name, price, tagline) and two brand colors (hex #1A73E8 and hex #34A853). The layout is locked, so only the text values change.

**Automation step** – Zapier watches the sheet for new rows. When a row is added, the Zap pulls the three text fields and the color code, then triggers a Canva “Create a design from template” action. The whole sequence takes roughly 3 seconds per quote.

**Output** – The Zap saves the generated image to a designated Google Drive folder and simultaneously posts the file to the Pinterest board via the Pinterest API. I can generate 30 quotes in a single run without manual intervention.

**Concrete numbers** –  
- 15 minutes to set up the Canva template (including color placement).  
- 2 minutes to configure the Zapier trigger and test the first run.  
- 1 minute to review the saved image before pinning.  

**Limitation / trade‑off** – The automated color matching sometimes shifts the brand palette by a few hex values, requiring a quick manual tweak in Canva before the pin goes live. This trade‑off speeds up volume but adds a brief verification step.
