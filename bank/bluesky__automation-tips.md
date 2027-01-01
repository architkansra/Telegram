# Automation tips

# My Automation Setup for Selling Digital Products

I run a small digital-products business where the money arrives while I’m asleep. The system is built on four connected pieces: a checkout page, a spreadsheet, an automation platform, and an email sequence. I set it up over two weekends, and it has processed roughly 40 sales a month without me clicking “send” on a single invoice.

Here is the exact flow.

**Step 1: Capture the sale.**  
A customer buys a $29 template through Gumroad. Gumroad sends a webhook to Make.com (formerly Integromat). Make logs the buyer’s email, the product, and the timestamp into a Google Sheet row. I use the sheet as a backup in case the email delivery fails.

**Step 2: Deltainstant delivery.**  
Make triggers ConvertKit to send the download link immediately. The email is plain text, no design, subject line: “Your download.” That email has a 94 percent open rate because it arrives exactly when the buyer expects it.

**Step 3: Follow up without being annoying.**  
Three days later, ConvertKit sends a short note asking if they opened the file. Seven days after that, it suggests a related $79 template. I wrote those emails once. They go out automatically to every new buyer.

**Step 4: Watch the errors.**  
Every Sunday morning I spend about twenty minutes scanning the Make scenario history. If a webhook failed, I resend the data manually. That is the only regular maintenance the system needs.

The honest trade-off is fragility. When Gumroad or ConvertKit changes an API field, the chain breaks and customers stop receiving their downloads. I have to fix it by hand, usually while people are emailing me asking where their purchase is. Automation saves time, but it does not remove the need to pay attention.
