# Automation tips

# My 3-Step Automation Setup for Online Earning

I run a small automated funnel that sells digital templates. Here is exactly how I built it without hiring a developer.

Step 1: I use Google Sheets as the database. Every time someone fills out my Typeform, a row gets added. I have three columns: email, product, and status.

Step 2: I connect Typeform to Make.com. When a new row appears, Make checks the status column. If it says "paid," it triggers the next step.

Step 3: Make sends the download link through Gmail and adds the customer to a ConvertKit sequence. The whole chain takes about 90 seconds to run after a purchase.

I set this up over one weekend. It now handles roughly 20 to 40 orders a month without me touching it.

The trade-off: if Make goes down or my Typeform webhook breaks, orders sit in the sheet until I notice and fix it manually. There is no built-in alert that tells me the pipeline stopped.
