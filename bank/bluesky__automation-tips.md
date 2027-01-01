# Automation tips

# Automation rules I actually use

I run a small online-earning system that captures leads, delivers digital products, and sends follow-up messages without me logging in every day. Here is how I built it.

First, every automation starts with a trigger and ends with a logged status. When someone submits my opt-in form, the data goes to a Google Sheet, then to an email sequence, then to a product delivery link. I build the chain in Make.com. The rule is simple: if step two fails, step three never runs. I learned this after losing 42 signups because a delivery email bounced and sat unnoticed for three days.

Second, I cap each workflow at five steps. Beyond that, one broken API connection stops the entire chain and takes longer to diagnose than it is worth. I keep a plain text file with the exact webhook URLs and error codes for each flow so I can fix a break in under ten minutes.

Third, I never automate the first human contact. The welcome message is automated, but the first reply to a customer question is written by me. Automation handles fulfillment; trust handles the sale.

The honest trade-off: I spend about four hours a month maintaining the pipes. If I skip that maintenance, the system earns nothing while I sleep.
