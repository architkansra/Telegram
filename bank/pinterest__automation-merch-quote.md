# Automation merch quote

# How I Automated Merch Quotes From 3 Hours to 12 Minutes

I run a small print-on-demand side business that handles custom t-shirts, mugs, and tote bags for local clubs and small brands. Six months in, I realized quoting was eating my evenings. Every request meant opening spreadsheets, checking vendor price tiers, adding decoration charges, and typing up a PDF by hand. So I built a quote automator, and it cut my quoting time from roughly 3 hours per batch to about 12 minutes.

Here is the exact setup.

## The problem I was solving

A typical quote request looked like this: "We need 48 navy t-shirts with a 2-color front print and 1-color back, plus 12 mugs with a wrap print." Each line item had different pricing rules. T-shirts had tiered volume pricing, mugs had a flat rate plus per-color surcharges, and setup fees kicked in at certain quantities. Doing this by hand meant juggling three vendor price sheets and one internal markup table.

## The tools I used

- **Google Sheets** as the single source of truth for pricing tables
- **Zapier** to connect the form to the sheet
- **Google Forms** for customer intake
- **DocuSign or plain PDF export** for the final quote document
- **A small Apps Script** for the calculation logic

Total monthly cost: roughly $30 for Zapier plus the Sheets and Forms I already used.

## Step-by-step build

### 1. Intake form with exact fields

I built a Google Form that asks for: item type, quantity, number of print colors, print locations, and requested turnaround. No free-text for anything I can enumerate. The form drops answers into a raw sheet tab.

### 2. Pricing tables with VLOOKUP

I keep three tabs: `TeePricing`, `MugPricing`, `TotePricing`. Each has columns for quantity range, base cost, per-color cost, and setup fee threshold. I use VLOOKUP with approximate match on quantity so the right tier is selected automatically.

### 3. Apps Script calculation layer

A script reads the raw intake row, pulls the right pricing table, applies my 40% markup, adds setup fees when quantity is below 24, and writes a formatted quote row to a `Quotes` tab. It also generates a plain-text summary I paste into a PDF template.

### 4. Zapier handoff

Zapier watches the `Quotes` tab. When a new row appears, it sends me an email with the summary and attaches the populated PDF. I review for 2 minutes and send.

## Numbers after 90 days

- Average quote time: 12 minutes (down from 3 hours)
- Quote accuracy errors: dropped from roughly 1 in 8 to 1 in 40
- Revenue impact: I took on 4 additional recurring clients because I could respond same day instead of next day

## The honest trade-off

The system breaks whenever a vendor changes their price sheet without telling me. Twice I quoted at stale prices and ate the difference on a 60-shirt order. I now set a calendar reminder to re-verify vendor pricing on the first of every month, and I added a "last verified" column to each pricing tab so I can see staleness at a glance.

If you are quoting fewer than 5 orders a month, this is probably overkill. Build it only when quoting becomes your bottleneck.
