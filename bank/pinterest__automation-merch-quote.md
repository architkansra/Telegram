# Automation merch quote

# How I Automated My Merch Quote Workflow and Stopped Losing Orders

Three years into running a small print-on-demand shop, I was still manually quoting every order. A customer would email asking "How much for 50 hoodies with a two-color front print?" and I'd open a spreadsheet, do the math, factor in garment cost, print setup, shipping, and send back a PDF. The whole thing took about twelve minutes per request. Some days I got forty requests. Do the math.

The worst part wasn't the time. It was the lag. If I took six hours to reply, a chunk of those customers had already moved on to a shop with instant pricing.

So I built an automated quote system. Here's the exact stack and the mistakes I made along the way.

## What "automation" actually meant in practice

I didn't need AI. I needed a calculator behind a form.

The core problem was simple: pricing rules were already defined. Garment base cost + print method cost + quantity tier + setup fee + shipping estimate. Every variable was known. I was just doing arithmetic slowly.

My first attempt was a Google Form that dumped responses into a Sheet, which triggered a Zapier automation to send a templated email. That worked for about two weeks before the edge cases broke it. Customers wanted inside tag printing. They wanted mixed sizes. They wanted rush turnaround. The template couldn't handle nuance, so I'd end up rewriting half the quotes anyway.

## The version that actually stuck

I rebuilt it using three tools:

**1. A pricing matrix in Airtable.** Every garment SKU, every print method, every quantity break, every add-on. One row per combination. This took about six hours to populate for my initial catalog of roughly 80 SKUs. I update it monthly when supplier costs change.

**2. A public quote form on my site built with Tally.** Tally's conditional logic let me show relevant fields based on earlier answers. If someone selects "embroidery," they see stitch count and placement options. If they select "screen print," they see color count. The form takes about 90 seconds to complete on a phone.

**3. A Make (formerly Integromat) scenario that does the heavy lifting.** When a Tally submission comes in, Make looks up the base garment cost in Airtable, applies the quantity tier discount, adds setup fees, calculates shipping based on weight and zone, and generates a quote. It then creates a PDF using a DocuSign template and emails it to the customer. Total runtime: about four seconds.

## The numbers that mattered

Before automation, my average response time was four hours during business hours, longer on weekends. Conversion from quote request to paid order sat around 31%.

After automation, average response time dropped to under two minutes. Conversion went to 54%. Not all of that is attributable to speed alone. The PDF included a "approve and pay" link right in the email, which removed a step where customers previously had to reply "yes" and wait for me to send an invoice.

Revenue per quote request roughly doubled. Some of that came from capturing orders I would have lost to lag. Some came from customers ordering more because the pricing was transparent and they could adjust quantities themselves on a follow-up form.

## The honest limitation

Here's the trade-off nobody talks about: I lost the conversation.

When I quoted manually, I'd sometimes notice a customer ordering 200 shirts for what looked like a corporate event. I'd mention bulk pricing on a second item, or suggest a complementary product. That upsell happened naturally because I was reading the request.

The automated system doesn't do that. It quotes exactly what was asked. My average order value on auto-quoted orders is about 15% lower than it was on manually quoted ones, even though conversion is higher. I'm working on adding a "frequently added together" section to the quote PDF, but it's a hack, not a fix. There's a real tension between speed and the human judgment that comes from reading between the lines of a request.

## If you're building this yourself

Start with the pricing matrix, not the automation. Most people build the fancy workflow first and then realize their underlying pricing data has holes. I found three SKUs where my listed cost was wrong, and two quantity tiers where I was actually losing money at high volumes. Fix the data before you automate the output.

Pick tools you can edit without a developer. I've changed my Airtable schema four times and my Tally form dozens of times. If I'd hired out the build, those iterations would have been expensive.

And keep a manual escape hatch. About 8% of my quote requests still get flagged for human review because they involve unusual combinations the form doesn't handle cleanly. Those go into a queue I check twice a day. The automation handles the routine. I handle the weird stuff. That split works.

The whole system cost me roughly $90 per month across tools, plus about thirty hours of setup spread over three weeks. It pays for itself before lunch on day one of any given month. The real return, though, is that I stopped being the bottleneck.
