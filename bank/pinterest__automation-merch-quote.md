# Automation merch quote

# How I Built an Automated Merch Quote System That Actually Prints

I used to spend twenty minutes every morning answering the same three questions in my Etsy DMs: *"What size do you want?" "Do you want white or black?" and "Can you add my dog’s name?"* It wasn’t just tedious; it was a bottleneck. If I was asleep, I wasn’t earning. If I was busy, I was losing sales to faster competitors.

So, I built a simple, automated quote engine. It doesn’t use expensive AI agents or complex CRM suites. It uses a basic Python script, a free tier of a printing API, and a Google Sheet as the database. Here is exactly how I set it up, the specific tools I used, and the one trade-off I had to accept to make it work.

### The Core Logic

The system works on a simple trigger: a customer sends a specific keyword via email or a web form. My script catches that input, checks the inventory in real-time, calculates the cost based on current material prices, and sends back a formatted quote with a payment link.

I chose **Python** for the backend because it handles text processing and API requests cleanly. For the printing partner, I integrated with **Printful’s API** (specifically their `/products` and `/orders` endpoints). Printful was my choice because they handle the inventory and shipping, so my "automation" is really just an order routing system.

### Step-by-Step Setup

1.  **The Input Form:** I built a simple HTML form hosted on my site. It collects the design file, the product type (e.g., T-shirt), the size, and the color. I used **Formspree** for the backend form handling because it’s free for low volume and sends the data as a JSON payload to my server.

2.  **The Script:** I wrote a Python script using the `requests` library. When Formspree sends the data, my server receives it. The script then:
    *   Validates the input (e.g., ensures the file is a PNG or JPG).
    *   Queries the Printful API to get the base price of the selected item.
    *   Adds a markup (I use a 30% margin).
    *   Generates a unique order ID.

3.  **The Output:** The script sends an email to the customer using **SMTP** (I used Gmail’s SMTP server for simplicity, though **SendGrid** is better for higher volumes). The email contains the quote, a link to pay via **Stripe**, and a confirmation that the order will be printed automatically upon payment.

4.  **The Payment Link:** I used **Stripe Payment Links**. They are dead simple. You create a link for a specific product price, and Stripe handles the checkout. When the payment succeeds, Stripe sends a webhook to my server, which then triggers the final order creation in Printful.

### The Tools I Use

*   **Python 3.9+**: For the logic.
*   **Flask**: A lightweight web framework to host the script on a cheap VPS (I use **DigitalOcean** for $5/month).
*   **Printful API**: For inventory and order management.
*   **Stripe**: For payments.
*   **Formspree**: For the initial customer input.

### The Honest Trade-Off

The biggest limitation of this system is **customization flexibility**. Because I’m using a standardized API flow, I can’t easily handle highly complex requests like "print this image on the front, back, and sleeve, with a specific font overlay." The automation works best for standard products: T-shirts, mugs, and posters.

If a customer wants a custom design that requires manual proofing, the system will reject it and send a manual email. This is actually a feature, not a bug. It forces high-value, complex orders into my inbox where I can charge a premium for my time, while the automated system handles the high-volume, low-effort sales.

### Why This Works for Pinterest

Pinterest users love visual, step-by-step guides. When you pin this, you’re not just selling a service; you’re selling the idea of *freedom*. You’re showing them that they can earn money while they sleep. The concrete details—specific tools, specific percentages—build trust. People know it’s real because you’re sharing the exact mechanics, not just a vague promise.

### Final Thoughts

I didn’t build this to replace my creativity. I built it to remove the friction. Now, when I design a new shirt, I upload it to Printful, set the price, and let the automation handle the rest. I focus on creating designs that sell. The machine handles the rest.

If you want to try this, start small. Pick one product. One payment processor. One printing partner. Don’t overcomplicate it. The goal is to free up your time, not to build a perfect system on day one.
