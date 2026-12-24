# Automation side hustles

# How I Built a Side Income Selling Small Automations (And Kept It Simple)

I didn't start with a product. I started with a spreadsheet.

A client was copying rows from a contact form into a CRM by hand, then sending a welcome email, then logging the task in a project tool. Thirty minutes per lead, ten leads a day. I wrote a small Make scenario that watched the form, created the contact, sent the email, and wrote the log row. Build time: two hours. I charged $180. They never asked about the build; they asked why they hadn't done it sooner.

That job paid for the next month of tooling and became the template for everything I sell now.

## What I Actually Sell

I don't sell "automation." I sell the removal of one specific repeating task. The pitch is always the same shape: "You do X every time Y happens. I'll make Y do X for you." That framing keeps scope small and prices honest.

The three automations I deliver most often:

1. **Lead intake routing.** Form submission → CRM record → welcome email → Slack ping. Tools: Make, Gmail, Slack. Typical price: $150–$300.
2. **Invoice follow-ups.** When an invoice is marked overdue in accounting software, send a polite reminder sequence and log replies. Tools: Make, QuickBooks/Xero webhook, email. Typical price: $200–$400.
3. **Report assembly.** Pull numbers from two or three sources into a single Google Sheet or Airtable view on a schedule. Tools: Make or a small Python script with cron. Typical price: $250–$500.

I avoid anything that touches money movement, legal workflows, or HIPAA-style data. Those are real businesses; I'm not staffed for them.

## The Stack I Use

- **Make** for most client work. Visual, easy to hand off, handles branching well.
- **Zapier** when the client already pays for it and wants to own the account.
- **Python + schedule/cron** when the logic is too conditional for a visual tool, or when data volume makes per-task pricing expensive.
- **Google Sheets / Airtable** as the "database" clients already understand.
- **A shared Notion page** per client with a one-page diagram, runbook, and my contact info.

I keep every build under one page of documentation. If the diagram needs a second page, the automation is too big and gets split into two smaller ones.

## How I Find Work

I don't run ads. I look for the same symptom in different businesses: someone copy-pasting between two tabs. Concretely:

- I ask past clients one question: "What did you do three times this week that felt dumb?" The answer is almost always an automation.
- I browse local service businesses' websites for "contact us" forms, then check whether their thank-you email arrives instantly or hours later. Slow equals opportunity.
- I charge a flat "automation audit" of $50 for a 30-minute screen share where I watch them work. Half the time they buy the fix on the spot.

Referrals started after the fifth client. Before that, it was pure outbound.

## Pricing and Effort

Realistic numbers from my own book:

- Average build: 2–4 hours.
- Average price: $220.
- Effective hourly rate: roughly $70–$90, which is good but not spectacular.
- Monthly recurring from maintenance and small tweaks: $400–$900.
- Hours per week at steady state: 4–6.

I bill 50% upfront, 50% on delivery. I don't do hourly. Hourly punishes me for getting faster, and I get faster every month.

## The Maintenance Problem (The Honest Part)

Automations break. APIs change field names. A client renames a folder and the path silently fails. A SaaS vendor deprecates an endpoint with two weeks' notice. This is the part that eats the margin if I'm not careful.

My rules now:

- Every build includes a "what to check when it stops" section in the runbook, with screenshots.
- I sell a $40/month "keep it alive" retainer that covers monitoring plus one fix per month. About 60% of clients take it.
- I set up Make's error-handling routes so failures email me, not the client.
- I refuse builds where the client's data lives in a tool with a history of breaking its API without warning.

The trade-off I accepted: I could charge more per build and skip retainers, but then I'd be the person getting 11 PM messages about broken Zaps. The retainer model is less glamorous and more stable. I'd rather have $600/month predictable than $1,200/month lumpy.

## What I'd Tell Someone Starting

Pick one industry and one tool. Learn it until you can build the common automations in an afternoon. Write down every build as a reusable template with a checklist. Charge for the outcome, not the hours. Document everything as if you won't be the one maintaining it—because eventually you won't want to be.

And don't automate the client's entire business in week one. Automate one task, prove it saved time, then ask what's next. Small wins compound into retainers, and retainers are where the side income actually becomes income.
