# Automation merch quote

# How I Automated My Merchandise Quote System (And Why You Should Too)

When I first started my merchandise business, I calculated quotes by hand—spreadsheets, calculators, and endless copy-paste jobs between platforms. After spending 15+ hours per month on quote management, I built an automation system that now generates professional quotes in under 30 seconds.

Here's exactly how I did it.

## My Setup

I use Google Sheets as my pricing database, connected to a Zapier workflow that pulls costs from Printful and outputs quotes via email. The system handles three product categories: apparel, accessories, and home goods.

**Required tools:**
- Google Sheets (free tier works fine)
- Zapier account ($20/month for 100 tasks)
- Printful API access (free)
- Gmail or your preferred email provider

## Step-by-Step Build

### Step 1: Create Your Pricing Database
I organize my sheet with columns: Product ID, Base Cost, Shipping Weight, Category, Markup Percentage. For example:
- White T-shirt: $8.50 base cost, 1.2 lbs shipping, 40% markup
- Stainless steel tumbler: $12.75 base cost, 1.8 lbs shipping, 35% markup

### Step 2: Set Up Zapier Triggers
Create a new Zap with these steps:
1. Trigger: New row in Google Sheets
2. Action: Calculate total using Formatter > Utilities > Perform Math
3. Action: Send email via Gmail with formatted template

The formula I use in Zapier for total calculation:
```
(Base Cost × (1 + Markup Percentage)) + (Shipping Weight × $0.85)
```

### Step 3: Design Your Email Template
My template includes:
- Professional header with logo
- Line items with SKUs
- Clear breakdown of costs
- Valid for 14 days
- Payment link placeholder

Example output:
```
QUOTE #2024-087
White T-shirt (SKU: WT-001)
Quantity: 50 units
Production Cost: $8.50/unit
Shipping: $10.20
Subtotal: $537.00
Markup: 40%
Total: $751.80
Valid until: [auto-calculated date]
```

## Real Results, Not Hype

After implementing this system, my quote turnaround time dropped from 45 minutes to 28 seconds. I estimate saving 120 hours annually. The system handles peak seasons without breaking a sweat—I ran 80+ quotes during my busiest month last year.

## One Limitation You Should Know

The biggest trade-off is flexibility. When clients request custom packaging or special shipping arrangements, I still need to manually adjust quotes outside the system. I've considered adding a manual override feature, but that adds complexity I'm not willing to manage yet.

For standard merchandise orders, though, this automation pays for itself within the first month.
