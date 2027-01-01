# Automation tips

# My 3-Step Automation Setup for Online Earnings

I run my online-earning system on three automations. Not twenty. Three.

First, lead capture goes into a Google Sheet through a form. When a new row appears, Make waits exactly 90 minutes, then sends a welcome email through SendGrid. That delay stops the message from feeling like an instant bot reply. I added one filter so it only triggers if the email field isn’t empty. That single filter cut my bounce rate by about 18 percent.

Second, when someone clicks the purchase link in that email, Stripe sends a webhook to Make. Make creates a row in a second Google Sheet labeled “paid” and starts a two-email onboarding sequence spaced 24 hours apart. I wrote the emails once. The sequence runs for every new customer without me touching it.

Third, the system pulls the “paid” sheet, sums the column, and sends me a Slack message with the total. I look at one number instead of logging into three dashboards.

The honest trade-off: I spend roughly four hours a month fixing broken connections when an API changes or a field name shifts. Automation saves time on delivery, but it does not remove maintenance. If you hate debugging, you will hate this.

That’s it. Three automations, two sheets, one number to check.
