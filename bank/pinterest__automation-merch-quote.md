# Automation merch quote

# Automation Merch Quote: My Simple System for Fast, Accurate Pricing

I used to quote custom merch like a scavenger hunt—supplier price in one tab, print fees in another, shipping in my head, and a margin target scribbled on a sticky note. Now I run quotes through one structured sheet and can price a 50-shirt, two-location print order in about three minutes instead of twenty.

Here is the exact setup I use for shirts, hoodies, tote bags, and mugs.

## 1. Build one cost table, not five

I keep a single tab named `Costs` with these columns:

- Product
- Supplier base cost
- Blank shipping allocation
- Print fee per location
- Packaging
- Platform or payment fee percentage
- Target margin percentage

Every quote starts from this table. If a supplier raises the blank cost by $0.75, I change it once and every future quote updates automatically.

## 2. Use quantity tiers instead of flat pricing

Flat per-unit pricing breaks down fast. A 12-shirt order and a 144-shirt order should not carry the same unit cost. I use four tiers:

- 1–24 units
- 25–49 units
- 50–99 units
- 100+ units

Each tier has a discount multiplier. For example, 25–49 units might reduce the print fee by 8%, while 100+ units reduces it by 18%. The multiplier lives in a separate `Tiers` tab so I can test pricing without touching the cost table.

## 3. Let the sheet do the quote math

On my `Quote` tab, I select the product and quantity tier from dropdowns. The unit price formula is:

```text
=ROUND((base_cost + print_fee + packaging + shipping_allocation) / (1 - platform_fee - target_margin), 2)
```

Then the line total is:

```text
=unit_price * quantity
```

I also add a small complexity buffer for orders with more than one print location:

```text
=IF(print_locations > 1, line_total * 1.07, line_total)
```

That 7% buffer covers extra setup, test prints, and the fact that multi-location jobs always take longer than planned.

## 4. Save the quote as a reusable template

I do not send raw spreadsheet rows to customers. I copy the final numbers into a simple quote template with:

- Item description
- Quantity
- Unit price
- Line total
- Turnaround window
- Deposit requirement
- Expiration date for the quote

I keep the template in the same folder as the sheet so the handoff takes under a minute.

## 5. Track what actually got accepted

I log every quote in a `Quote Log` tab with these fields:

- Date sent
- Customer type
- Product
- Quantity
- Quoted total
- Outcome: won, lost, or pending
- Notes

After a few months of this, I can see patterns. For me, the biggest signal is not price alone. Quotes with a clear deposit request and a defined expiration date close more often, even when the total is higher.

## My honest limitation

Automation is great for standard blanks, standard print locations, and predictable quantities. It is not great for edge cases. If an order has custom packaging, specialty inks, unusual placements, or more than three print locations, I still review it manually. The sheet gives me a fast starting number; it does not replace judgment on weird jobs.

If I had to keep only one part of this system, it would be the single cost table. Everything else can be rebuilt, but scattered pricing
