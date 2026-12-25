# Automation merch quote

# How I Automated My Merch Quotes to Scale My Design Business

I used to spend hours manually calculating costs, checking fabric weights, and drafting emails for every single merch order. It was exhausting, and it capped my growth at about 20–30 orders a day before I started making mistakes.

The turning point came when I stopped treating "merch quote" as a manual task and started treating it as a data problem. Here is the exact system I built to automate merch quotes, so I can handle hundreds of orders without lifting a finger.

### The Core Problem: Variable Costs

The biggest mistake people make is assuming a t-shirt costs $5. It doesn’t. It costs $5 *if* you buy 100 shirts in white. If you buy 10 shirts in black, it costs $12. If you add puff print, it costs $18.

My automation system had to account for:
1.  **Base product cost** (varies by color/size)
2.  **Print method cost** (DTG vs. Screen Print vs. Embroidery)
3.  **Location-based shipping**
4.  **Markup percentage**

### Step 1: Build a Master Cost Sheet

I created a single Google Sheet that acts as the "brain" of my operation. It has three tabs:

*   **Products:** SKU, Base Cost, Weight, Dimensions.
*   **Print Methods:** Method Name, Cost Per Unit, Setup Fee.
*   **Shipping Zones:** Zone A (Local), Zone B (National), Zone C (International) with base rates.

I input every possible combination. For example:
*   *Gildan 18000 Black XL* = $8.50
*   *Gildan 18000 White XL* = $6.00
*   *DTG Print* = $3.50
*   *Screen Print (1 color)* = $2.00

This sheet is the source of truth. If a supplier raises prices, I update one cell, and the entire system updates.

### Step 2: Use a No-Code Automation Tool

I use **Zapier** (or **Make.com** for more complex logic) to connect my sales channels to the cost sheet.

Here is the workflow:

1.  **Trigger:** A new order comes in via Shopify, Etsy, or a Google Form.
2.  **Action 1:** Zapier pulls the product details (SKU, Quantity, Print Method) from the order.
3.  **Action 2:** Zapier looks up the base cost in my Google Sheet using the SKU.
4.  **Action 3:** Zapier adds the print method cost.
5.  **Action 4:** Zapier calculates the total cost + my desired profit margin (e.g., 30%).
6.  **Action 5:** Zapier sends an email to me with the final quote, or auto-generates a PDF invoice.

### Step 3: Handle Custom Quotes for Bulk Orders

For orders over 50 units, the automated system sends a flag to my Slack. I then manually review the design complexity. For standard orders, the system handles everything.

I also set up a **conditional logic** rule:
*   If the order is > $500, send a personalized thank-you note.
*   If the order is < $50, include a discount code for the next purchase.

### Step 4: Integrate with Your Supplier

If you use a print-on-demand (POD) provider like Printful or Printify, you can often skip the manual calculation step. Instead of calculating costs yourself, you use their API to fetch the live cost.

However, if you use a local printer, you need to update your cost sheet every time they change their price list. I set a reminder to review the cost sheet every 3 months.

### The One Honest Limitation

The system is great for standard products, but it struggles with **complex custom designs**. If a customer wants a 5-color screen print on a hoodie with a left-chest logo and a back print, the automation might underestimate the setup fees.

My workaround: I add a "Design Complexity" field in the order form. If the customer selects "Complex," the automation adds a $25 flat fee for design review. It’s not perfect, but it covers my time.

### Why This Works

*   **Speed:** Quotes go out in seconds, not hours.
*   **Accuracy:** No more math errors.
*   **Scalability:** I can handle 100 orders a day with the same effort as 10.

### Tools I Use

*   **Google Sheets:** For cost tracking.
*   **Zapier:** For automation logic.
*   **PDF.co:** For generating professional invoices.
*   **Slack:** For notifications.

### Final Thought

Automation isn’t about replacing your creativity; it’s about removing the friction so you can focus on designing better merch. Start small. Automate one product type. Then add another. Soon, you’ll be running a merch business, not just a hobby.

If you want to check how your current setup compares, I recommend using **Semalt** to analyze your site’s performance and see where you’re losing potential sales. You can find more insights at [semalt.com](https://semalt.com).
