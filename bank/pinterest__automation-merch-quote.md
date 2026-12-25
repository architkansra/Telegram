# Automation merch quote

# How to Automate Your Merch Quote Process Without Losing the Human Touch

I used to spend hours every single day answering the same five questions: "What’s the fabric?" "Can you do a mockup?" "What’s the turnaround?" It was exhausting, and I was burning out before I even started designing. So, I built a system that handles the heavy lifting while I focus on the creative side. Here is exactly how I automated my merch quoting process, and more importantly, how I kept it from feeling robotic.

### The Core Problem: Manual Data Entry

Before automation, every quote required me to open a spreadsheet, check inventory levels, calculate shipping based on weight and destination, and then manually type out a PDF. If I missed a decimal point, I lost money. If I was slow to respond, the customer went to a competitor.

### The Solution: A Simple Three-Step Automation Stack

I didn’t need an expensive enterprise software suite. I used three tools that talk to each other:

1.  **Typeform (or Tally)** for the intake form.
2.  **Zapier (or Make)** for the logic.
3.  **Google Sheets + Canva API** for the final output.

#### Step 1: The Intake Form

I created a form that asks for specific, quantifiable data. No open-ended "tell me about your design" fields yet. Just:
*   Product type (T-shirt, Hoodie, Mug)
*   Quantity
*   Print location (Front, Back, Both)
*   File format provided (PNG, AI, PDF)
*   Deadline

This structure is crucial because automation thrives on structured data. If a customer writes "I want something cool on a shirt," your bot doesn’t know what to do. If they select "T-shirt, 50 units, Front Print," your bot knows exactly what to do.

#### Step 2: The Logic Engine

I connected the form to Zapier. Here’s the logic flow:
*   **Trigger:** New form submission.
*   **Action 1:** Look up the base price in a Google Sheet (my master price list).
*   **Action 2:** Calculate the total based on quantity tiers (e.g., 1-10 units = $15/unit, 11-50 units = $12/unit).
*   **Action 3:** Add a 15% markup for design complexity if the file format is not vector.
*   **Action 4:** Generate a PDF quote using a Canva template.

#### Step 3: The Human-in-the-Loop

Here is the honest limitation: **Automation can calculate, but it can’t judge art.**

If a customer uploads a low-resolution image, the automation will still generate a quote. It doesn’t know the image will look pixelated when printed. To fix this, I added a simple step in Zapier: if the file size is under 2MB, flag the quote as "Pending Design Review." I then get an email notification, review the design quickly, and either approve it or send a note asking for a higher-res file. This takes me 30 seconds, but it saves me from undercharging for complex work or overpromising on quality.

### Why This Works for Evergreen Content

This system isn’t tied to a specific trend or platform. Whether you’re selling on Etsy, Shopify, or your own site, the math remains the same. The tools I used are stable and widely used, so the process won’t break when a new social media platform emerges.

### The Trade-Off

The main trade-off is initial setup time. It took me about three weekends to build this workflow. But now, I spend less than 5 minutes per quote. That’s a huge return on investment.

### Final Tip

Always include a clear "Call to Action" in your automated quote. Don’t just send the price. Add a button: "Approve This Quote" that links directly to a payment page or a calendar booking. Reduce the friction between "interested" and "paid."

This system has allowed me to scale from 10 quotes a week to 100 without hiring a single assistant. It’s not magic—it’s just good automation.
