# AI workflows

# How I Run My Online Earnings With AI Workflows

I built my first AI workflow after losing three hours to manual data entry. I was copying product descriptions from a supplier spreadsheet into a listing tool, then rewriting them for my shop. It was repetitive, and I kept making typos. Now I run the same process in under ten minutes without touching the keyboard. I want to show you the exact setup I use, what it costs, and where it still needs me.

## The Workflow I Use Every Week

I process about 40 product listings per week. Here is the four-step sequence that handles the bulk of it.

**Step 1: Trigger.** A new row appears in a Google Sheet where my supplier uploads raw product data. That sheet feeds into Make, an automation platform I chose because its visual builder is easier to debug than Zapier and its pricing scales better for high-volume runs.

**Step 2: Rewrite.** Make sends the raw product title and description to the ChatGPT API with a prompt I wrote once and saved. The prompt instructs the model to rewrite the copy in my shop’s voice, keep it under 150 characters for the meta description, and highlight two specific benefits. I do not use the default “write a product description” prompt; mine includes examples of good and bad listings from my own store so the output matches my brand.

**Step 3: Review and format.** The rewritten text lands in an Airtable base. I open it, scan for hallucinated features, and hit “approve.” This manual checkpoint takes about 30 seconds per item. Once approved, Make pushes the final copy to my store via its API and marks the row as complete in Google Sheets.

**Step 4: Log.** Every finished listing is logged in Airtable with the date, product SKU, and time saved. I review that log once a month to verify the workflow is actually cutting my labor.

## What It Costs

My monthly stack runs roughly $21:
- Make: $9
- ChatGPT API: about $12, depending on volume
- Airtable: free tier
- Google Sheets: free

That replaces roughly ten hours of manual work per week. At my billing rate, the workflow pays for itself in the first hour.

## How I Set It Up

1. **Map the data.** List every field you need: title, description, price, SKU, image URL. Do not start building until you know exactly which columns feed which step.
2. **Write one prompt.** Keep it under 200 words. Include tone, length constraints, and two before-and-after examples.
3. **Connect the apps.** Use Make to link Google Sheets to the AI API, then to Airtable, then to your store or delivery method.
4. **Add the human gate.** Never let AI publish directly without a review step. I learned this after one workflow described a cotton shirt as “waterproof.”
5. **Run a batch of ten.** Check every output. Adjust the prompt. Then turn it on.

## The Limitation

The honest trade-off is maintenance. When my supplier changes a column header or the API pricing shifts, the workflow breaks and I spend an hour fixing it. Automation does not mean “set and forget”; it means “set and monitor.”

If you are comfortable spending an afternoon on setup and ten minutes a week on oversight, this kind of workflow can handle the repetitive part of your online earnings while you focus on the decisions that actually require your judgment.
