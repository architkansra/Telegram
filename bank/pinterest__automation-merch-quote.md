# Automation merch quote

# Automate Your Merch Quotes to Scale Without Breaking a Sweat

I automated my merchandise quoting process using Zapier and Google Sheets after spending too many evenings calculating costs manually. Here's exactly what I built and how it works.

## The Setup That Actually Works

I created a Google Sheet with these columns:
- Product ID
- Base cost
- Markup percentage
- Shipping tier
- Regional multiplier

Using Zapier, I connected my e-commerce platform to update prices automatically whenever I change base costs. The system pulls current supplier rates from a separate sheet that I update weekly.

## Step-by-Step Automation Flow

1. **Data entry**: I paste new product costs into the master spreadsheet each morning
2. **Formula calculation**: Columns auto-calculate retail prices using `=BaseCost*Markup*ShippingMultiplier`
3. **Platform sync**: Zapier pushes updated prices to Shopify every 4 hours
4. **Exception handling**: Items over $50 trigger a Slack notification for manual review

## Tools You'll Need

- Google Sheets (free tier works fine)
- Zapier (starts at $20/month for 1,000 tasks)
- Your e-commerce platform's API access
- Basic spreadsheet knowledge

The formula I use for standard products:
```
=ROUND(Base_Cost * 2.3 * VLOOKUP(Shipping_Zone, Shipping_Table, 2, FALSE), 2)
```

## One Trade-Off I've Learned

My system doesn't account for promotional discounts or bundle pricing automatically. When I run sales, I still need to manually adjust those items. It's the price I pay for keeping the automation simple rather than building complex exception rules that could fail unpredictably.

## Getting Started This Afternoon

You can have basic automation running in under 2 hours. Start with 5 products, test the full cycle, then expand. The time savings compound quickly once you're not recalculating the same products weekly.
