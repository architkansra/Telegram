# Automation merch quote

# How I Automated My Merch Quotes to Stop Chasing Clients

I used to spend half my day just figuring out how much to charge for a single design. I’d stare at the screen, do a quick mental math check, send a quote, wait three days for a reply, and then realize I’d undercharged by twenty percent. It was exhausting.

Now, I have a simple system that calculates the quote for me in seconds. It’s not magic; it’s just a few specific tools linked together. Here is exactly how I set it up, so you can stop guessing and start getting paid what you’re worth.

### The Core Tools I Use

I don’t use expensive enterprise software. I use three free or low-cost tools that talk to each other:

1.  **Google Sheets** as the database.
2.  **Zapier (free tier)** to connect the sheets to my email.
3.  **Canva** for the actual design files.

### Step 1: Build the Price Calculator Sheet

First, I created a Google Sheet with three columns:
*   **Column A:** Product Type (e.g., T-Shirt, Mug, Sticker)
*   **Column B:** Base Cost (what I pay to produce it)
*   **Column C:** Profit Margin (I set this to 50% for most items, 70% for custom art)

In Column D, I added a formula: `=B2*C2`. This gives me the profit. In Column E, I added `=B2+D2`. This is the final price.

I named this sheet "Merch Price List." I shared it with "Anyone with the link can view." This link is crucial.

### Step 2: Set Up the Zap

I went to Zapier and created a new Zap.
*   **Trigger:** When a new row is added in Google Sheets.
*   **Action:** Send an Email via Gmail.

In the email body, I wrote a simple template:

> Hi [Client Name],
>
> Here is the quote for your [Product Type]:
>
> **Item:** [Product Name]
> **Price:** $[Price from Column E]
>
> To proceed, please confirm by replying to this email.
>
> Best,
> [My Name]

I mapped the fields so that the client’s name and the product type from the sheet automatically filled into the email.

### Step 3: The Human Touch

Here’s the part most people miss. The automation sends the price, but I still send a personal note. I keep a separate Notion doc with 5-10 pre-written friendly openers. I copy-paste one, add the client’s name, and hit send.

### Why This Works

The automation handles the math. I handle the relationship. I’ve found that clients trust a specific number more than a vague "let’s discuss." By giving them a clear price immediately, I reduce back-and-forth emails by about 80%.

### One Honest Limitation

This system works great for standard products. But if a client wants a complex, multi-layered illustration, the automated quote might be too low. I’ve learned to add a manual review step for any order over $50. I check the complexity myself before the Zap fires. It’s a small extra step, but it saves me from losing money on big jobs.

### How to Start Today

1.  Create your Google Sheet with your base costs.
2.  Set up the Zapier connection.
3.  Test it with a fake order.

Once it’s running, you can focus on creating better designs instead of doing math.
