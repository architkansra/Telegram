# Automation merch quote

# How I Built an Automated Merch Quote System That Actually Prints

I used to spend hours manually calculating costs for custom t-shirts, mugs, and hoodies for my clients. If I messed up a size chart or misread a fabric weight, I lost money. So, I built a simple automation system that generates accurate quotes instantly. It’s not magic; it’s just connecting a few APIs and doing the math right.

Here is exactly how I set it up, the tools I used, and one trade-off you need to know about.

## The Core Tools

I didn’t build this from scratch. I used three main components:

1.  **Printful API**: This is the backbone. It handles the inventory, printing, and shipping. I used their API to pull real-time product costs based on size, color, and print area.
2.  **Zapier**: This connects my form to the API. It listens for new submissions and triggers the calculation.
3.  **Google Sheets**: I use this as the database for my pricing rules and client history. It’s easy to update and I can access it from anywhere.

## Step-by-Step Setup

### 1. Define Your Pricing Rules
Before automating, you need clear rules. I created a sheet with columns for:
*   Product Type (T-shirt, Hoodie, Mug)
*   Base Cost (from Printful)
*   Print Cost (based on number of colors/locations)
*   Markup Percentage (I use 30% for standard items, 40% for complex designs)
*   Shipping Cost (flat rate or calculated by weight)

### 2. Connect Printful to Zapier
I created a Zapier zap that triggers when a new row is added to my Google Sheet. The action is “Send a Request” to the Printful API. I used the `/products` endpoint to get the base cost for the selected item and size.

### 3. Calculate the Quote
In Zapier, I added a “Formatter” step to do the math:
*   `Total Cost = Base Cost + Print Cost`
*   `Quote Price = Total Cost * (1 + Markup Percentage)`
*   `Final Quote = Quote Price + Shipping`

I then used another Zapier action to send an email to the client with the final quote in a clean, professional format.

## The Trade-Off: Complexity vs. Speed

The biggest limitation of this system is that it only works for standard Printful products. If a client wants a custom fabric blend or a unique cut that isn’t in Printful’s catalog, the automation breaks. I have to manually intervene for those cases. It’s a small price to pay for the speed I gain on 95% of orders, but it means I can’t fully automate niche requests.

## Why This Works

*   **Consistency**: Every quote is calculated the same way. No more guessing.
*   **Speed**: Clients get a quote in seconds, not hours.
*   **Scalability**: I can handle 100 orders a day without hiring more staff.

If you’re just starting out, don’t overcomplicate it. Start with Printful and Zapier. Once you’re comfortable, you can add more tools like CRM integration or custom branding. The key is to keep the first version simple and reliable.
