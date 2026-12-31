# Automation merch quote

# How to Build an Automated Merch Quote System That Actually Pays You

I used to spend hours manually calculating costs, checking margins, and replying to "How much for 50 shirts?" emails. It was tedious, and I was losing money because I was bad at quick math under pressure. So, I built a simple automation system that handles the quoting process for me. Now, when a potential buyer asks for a price, they get an instant, accurate quote, and I get the order without lifting a finger.

Here is exactly how I set it up, the tools I used, and one honest limitation you need to know about.

### The Core Tools

I didn’t use a complex enterprise software suite. I used three specific tools that talk to each other:

1.  **Printful (or Printify):** This is my print-on-demand partner. They handle printing, shipping, and inventory. I linked my store to them so they know exactly what my base costs are.
2.  **Zapier:** This is the glue. It watches for new leads or form submissions and triggers actions.
3.  **Google Sheets:** This is my database. It stores my product catalog, base costs, and profit margins.

### Step-by-Step Setup

**1. Build Your Price Matrix in Google Sheets**
I created a sheet with columns for:
*   Product Type (T-shirt, Hoodie, Mug)
*   Size (S, M, L, XL)
*   Color
*   Base Cost (from Printful)
*   Desired Profit Margin (e.g., 30%)
*   Final Price Formula

I used a simple formula: `=Base Cost / (1 - Margin)`. This ensures my profit is always a percentage of the final sale price, not just a flat add-on.

**2. Connect Printful to Your Store**
I connected my Shopify/Etsy store to Printful. This ensures that when an order comes in, the cost is accurate. I also made sure my product listings had clear variants (size, color) so the automation knows which base cost to pull.

**3. Set Up the Zap in Zapier**
*   **Trigger:** New Form Submission (from Typeform or JotForm) OR New Email (if you use a simple email-to-sheet trigger).
*   **Action:** Search for the product in your Google Sheet.
*   **Action:** Send an Email (via Gmail or SendGrid) with the calculated price.

I designed a simple form where customers select their product, size, and quantity. The Zap reads these inputs, finds the corresponding row in my Google Sheet, calculates the total, and emails it back.

### The Honest Limitation

The biggest limitation of this system is **customization complexity**. If a customer wants a unique design that isn’t in your pre-set catalog, or if they want a bulk order with a discount that doesn’t fit your standard margin, the automation will quote the standard price. You might lose a sale because the price seems high, or you might overcharge and lose a customer. I handle this by adding a note in the automated email: *"This is a standard quote. For custom bulk orders or unique designs, reply to this email for a personalized quote."* This captures the high-value leads that need human touch.

### Why This Works for Pinterest Design Pins

When you create Pinterest pins for your merch, you’re driving traffic to a landing page. If that landing page has a quote form, the automation kicks in immediately. The user gets instant gratification, and you get a qualified lead. It’s not just about selling; it’s about filtering out the "just looking" crowd and focusing on people ready to buy.

### Final Tips

*   **Test Your Form:** Before launching, fill out the form yourself. Check if the email arrives. Check if the price is correct.
*   **Keep It Simple:** Don’t ask for too much information. Name, email, product, size, quantity. That’s it.
*   **Update Your Sheet:** When you change prices on Printful, update your Google Sheet immediately. Outdated prices will kill your trust.

This system runs in the background. I wake up to orders, not quotes. It’s not perfect, but it’s profitable.
