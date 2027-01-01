# Automation tips

# My 3-Step Automation Setup for Online Earnings

I run a small automated funnel that sells digital templates. Here is exactly how I set it up, step by step.

Step 1: Capture. I use Tally forms to collect email addresses. When someone submits, the data hits a Make.com scenario within 30 seconds.

Step 2: Filter. I added a router in Make. Only submissions with a valid email domain pass through. Fake entries drop to a separate Google Sheet tab so I can review them later without cluttering my main list.

Step 3: Deliver and follow up. Valid leads get added to ConvertKit. They receive a welcome sequence: one email immediately, another after 24 hours, and a product offer on day three. The product is hosted on Gumroad. When a purchase happens, Gumroad sends a webhook back to Make, which tags the customer in ConvertKit and moves them out of the sales sequence.

This setup handles about 120 signups per month. Roughly 8 percent buy the $29 offer. I spend roughly 20 minutes a week checking the fake-lead tab and tweaking subject lines. Everything else runs without me touching it.

The trade-off is that if Gumroad’s webhook fails, customers do not get the tag, and they keep receiving sales emails after they already bought. I check the Make logs once a week to catch those breaks before they become refund requests.
