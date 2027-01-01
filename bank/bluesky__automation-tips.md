# Automation tips

# Automation tips for online earning systems

I run my online earning system on a stack of Make, Airtable, Gumroad, and ConvertKit. The rule I follow is: automate the delivery, never the relationship.

Here is the exact flow I use:
1. A customer buys on Gumroad. The webhook hits Make.
2. Make writes the buyer's email and product to Airtable.
3. Airtable triggers a three-email welcome sequence in ConvertKit.
4. A second Make scenario logs the sale to a Google Sheet for tax tracking.
5. Once a month, I export the sheet and reconcile it against Stripe.

The numbers: this setup handles about 40 sales a month with under five minutes of manual work. The trade-off is that when an API changes or a payment fails, I spend an hour debugging the scenario instead of earning. Automation removes repetition, but it does not remove maintenance.
