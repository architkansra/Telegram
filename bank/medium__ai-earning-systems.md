# AI earning systems

# I Built a Small AI Earning System That Pays Me While I Sleep — Here's the Exact Stack

I spent roughly $340 and one weekend building a pipeline that now generates between $400 and $900 a month with about three hours of maintenance weekly. It is not passive income in the Instagram sense. It is a small machine with moving parts, and it breaks when I ignore it. But it works, and I can explain every bolt.

Here is the system, the numbers, and the one trade-off I would not repeat.

## What the system actually does

The pipeline has four stages: find a buyer intent, produce a deliverable, get it in front of the right person, and collect payment. AI touches stages one through three. Stage four is just Stripe.

I started with a narrow niche: small law firms that need plain-English FAQ pages for their websites. Not glamorous. That is the point. Glamorous niches have bidding wars. Boring niches have clients with budgets and low competition.

## The stack (with real costs)

- **Prospecting:** Apollo free tier plus a Google Sheets scraper I wrote with the ChatGPT API. Cost: $0 to $20 per month depending on volume. I pull law firm domains, then use the model to draft a personalized first line referencing something real on their site.
- **Deliverable production:** Claude for first drafts of FAQ content, then a manual pass by me. Cost: roughly $25 per month on API usage.
- **Outreach sending:** Instantly on a warmed domain. Cost: about $37 per month for the sender account plus $12 for the domain.
- **Payment and fulfillment:** Stripe plus a Notion portal where clients receive their files. Cost: Stripe fees only, about 2.9 percent plus 30 cents per transaction.
- **Orchestration:** Make.com tying the sheet, the API calls, and the email tool together. Cost: $9 per month.

Total fixed cost runs about $103 per month before variable API overage. That is the number I optimize against. If a month drops below $103 in revenue, the system is losing money and I shut it down to debug.

## The numbers that matter

My reply rate on cold email sits between 4 and 6 percent. Of those replies, about one in four becomes a paid client at an average ticket of $240. So the math is roughly: 500 sends, 25 replies, 6 clients, $1,440 gross. In practice I land between $400 and $900 because I do not send 500 quality emails every month. I send about 200 to 300. The bottleneck is not the AI. It is my willingness to review the prospect list before sending.

That last sentence is the part most people skip. The AI will happily email a dead law firm or a solo practitioner who cannot afford you. I spend 45 minutes per batch cleaning the list. That 45 minutes is where the money lives.

## The honest limitation

Here is the trade-off I would not repeat: I let the model write the entire first draft of every FAQ page in the early months. Clients could tell. Not because the writing was bad, but because it was generic in a way that felt interchangeable. I had two clients request revisions that effectively rewrote 80 percent of the deliverable, which destroyed my effective hourly rate.

The fix was boring. I now use AI for structure, an outline, and a first pass at each section, then I write the intro and closing paragraph myself in a voice that sounds like a person who has actually talked to a lawyer. That added about 20 minutes per deliverable and raised my revision request rate from 40 percent to under 10 percent. Net result: fewer clients needed, higher margin, less churn.

## How to start without my mistakes

If you want to replicate this, do not start with the tools. Start with the buyer. Pick a profession with websites, budgets, and a recurring need for written content. Then find five real businesses in that niche and ask, plainly, what they wish their website said better. Build the deliverable manually once. Only then automate the production of that exact deliverable.

The most common failure mode I see is people building an AI pipeline first and hunting for a use case second. That is how you end up with a beautifully automated machine that produces something nobody buys.

## The maintenance reality

Three hours a week breaks down like this: one hour cleaning and sending the next prospect batch, one hour reviewing AI drafts before they go to clients, and one hour handling replies, invoices, and edge cases. If I skip the middle hour, quality drops within two weeks and replies dry up within a month. The system is not self-driving. It is self-sustaining only if I keep my hands on one specific lever, which is quality review.

That is the honest version. It is not a business you buy. It is a business you tend. If that sounds like work, that is because it is. But it is work I can do from a laptop, at hours I choose, with a cost base of about $103 a month and a ceiling I have not hit yet.
