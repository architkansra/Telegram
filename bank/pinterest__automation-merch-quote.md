# Automation merch quote

# How I Automated My Merch Quotes to Scale From One Shirt to One Hundred

I used to spend my entire Friday afternoon manually calculating costs, checking fabric weights, and emailing quotes to potential clients. It was tedious, prone to human error, and it capped my income at the number of hours I could physically type.

Now, I run an automated merch quoting system that handles the heavy lifting. I don’t just guess prices; I use a structured logic that accounts for base costs, printing methods, and profit margins in real-time. Here is exactly how I built it, the tools I use, and the one trade-off you need to accept to make it work.

## The Core Logic: Base Cost + Variable Cost = Quote

The secret isn’t a magic app; it’s a simple spreadsheet logic that you can replicate in any no-code automation tool like Zapier or Make.com. I start with a master sheet of my base costs.

1.  **Base Garment Cost:** I track the wholesale price of each shirt style (e.g., Bella+Canvas 3001 at $4.50).
2.  **Print Method Cost:** I assign a fixed cost per print type (e.g., DTG at $3.00, Vinyl at $1.50).
3.  **Color/Location Surcharge:** I add $0.50 for each additional color or print location.

When a client requests a quote, my automation pulls their selection, plugs it into this formula, and adds my desired margin (usually 40-50% for merch). The result is a precise, profitable number instantly.

## The Tools I Use

I don’t need a complex software suite. I use three main components:

*   **Google Sheets:** This is my database. It holds all SKU numbers, base costs, and print options. I use `VLOOKUP` or `XLOOKUP` functions to pull data automatically.
*   **Make.com (formerly Integromat):** This is the engine. It monitors my email or a simple web form for new requests. When a new lead comes in, Make.com reads the form data, queries Google Sheets for the correct costs, calculates the total, and sends a formatted email back to the client.
*   **Canva:** I use this to generate the visual mockup that accompanies the quote. The automation can trigger a Canva template update with the client’s name and design, creating a professional-looking PDF attachment.

## Step-by-Step Setup

1.  **Create Your Master Sheet:** List every product variant. Columns should include: SKU, Base Cost, Print Cost, Max Colors, and Status.
2.  **Build the Form:** Use Google Forms or Typeform to collect client details. Ensure fields match your sheet columns exactly (e.g., "Shirt Style" must match the sheet exactly).
3.  **Connect to Make.com:** Create a scenario that triggers on "New Form Response."
4.  **Add the Calculation Module:** In Make, use the "Calculate" module to apply your margin formula. For example: `(Base Cost + Print Cost) * 1.5`.
5.  **Send the Email:** Use the Gmail module to send a pre-written template. Use variables from the form to personalize the greeting and the final price.

## The Honest Limitation: The "Custom Design" Gap

The biggest trade-off with this system is handling highly custom or complex designs. My automation works perfectly for standard placements and limited colors. If a client wants a full-wrap print with five different textures, my automated quote might be off by 10-15% because the automation can’t "see" the complexity.

To fix this, I set a rule: if the design file is larger than 5MB or has more than 4 colors, the automation flags it for manual review. I get an alert, review the design myself, and adjust the quote. This keeps 90% of my work automated while ensuring I don’t undercharge for complex jobs.

## Why This Works for Pinterest

When you pin this process, focus on the visual of the "Automated Workflow." Show a screenshot of your Make.com scenario or your Google Sheet with formulas. People love seeing the *mechanism* behind the money. Use keywords like "passive income," "merch automation," and "scaling your brand."

This system doesn’t just save time; it gives you the confidence to say yes to more clients because you know your profit margin is protected every single time.
