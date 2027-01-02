# Automation side hustles

# The Automation Side Hustle That Actually Paid Off: Selling Zapier and Make Workflows to Small Businesses

Three years ago I was spending my evenings building automations for my own freelance work — auto-invoicing, lead routing, report generation. At some point a client asked, "Can you build something like that for my business?" I said yes, charged $400, and the project took me about six hours. That was the moment I realized the automation skills I'd been treating as personal productivity were actually a sellable service.

Since then I've sold roughly 40 of these projects. Not all big. Some were $150 one-off zaps. A few were $3,000+ retainer setups. Here's how the model works, what I actually build, and where it breaks down.

## What clients actually want built

Small business owners don't want "automation." They want the thing that stops eating their Monday morning. The five requests I get most often:

1. **Lead routing.** Form submission on their site → create CRM contact → assign to salesperson → Slack notification → follow-up email. Usually 4-6 steps.
2. **Invoice + reminder sequences.** Stripe charge succeeds → generate invoice in QuickBooks → email PDF → if unpaid in 7 days, send reminder. I've built this one maybe twelve times.
3. **Review collection.** Job marked complete in their field service software → wait 2 days → text review link → if reviewed, tag customer in CRM. If not, wait 5 days and text once more.
4. **Report generation.** Pull numbers from Shopify, Mailchimp, and Google Ads weekly → dump into Google Sheet → email PDF snapshot to owner every Monday.
5. **Onboarding sequences.** New client signs → create project folder in Drive → create task list in Asana → send welcome email with intake form → notify team channel.

Notice the pattern: these are all linear, well-defined, trigger-action workflows. That's the sweet spot. The moment someone says "and then it should decide based on..." I start asking harder questions, because branching logic is where Zapier projects balloon from 4 hours to 20.

## The tools I use and why

- **Zapier** for clients who want to own and edit their own automations. The UI is friendlier. I build, document, hand over. Most clients can tweak a filter later without calling me.
- **Make (formerly Integromat)** for anything with data transformation, looping, or cost sensitivity. Make is cheaper at volume and handles JSON better. I use it for report generation and anything with arrays.
- **n8n** self-hosted for clients with data privacy concerns or high volume. One client runs 50,000+ executions monthly; Zapier would've cost them ~$400/mo, n8n on a $20 VPS costs nothing extra.
- **Google Sheets** as the universal intermediate database. Every client already has it. Every client can read it. I use Sheets as the "source of truth" layer so clients can see what's happening without logging into Zapier.

I avoid building custom code solutions unless there's no other option. The selling point is that I leave behind something maintainable. A Python script on a server is not maintainable by a landscaping company owner.

## Pricing that works

I've settled into three tiers after a lot of trial and error:

- **$150-300:** Single trigger, 3-5 steps, one app connection. Think "new form submission → Slack message + email." I batch these and do 3-4 in a Saturday.
- **$500-1,200:** Multi-step workflow with one branch or data transformation. The lead routing example above. Usually 4-8 hours including testing.
- **$1,500-3,500:** System setup. Multiple connected workflows, documentation, training call, 30 days of support. This is where the real money is but also where scope creep lives.

My effective hourly rate on the small jobs is actually higher than the big ones. A $200 zap that takes 90 minutes is great. A $2,500 system that takes 25 hours because the client keeps changing requirements is not. I now require a written scope and a 50% deposit before starting anything over $500.

## Finding clients

I don't run ads. The channel that worked: I offered free automation audits to three local business owners I knew. I spent 45 minutes with each, identified 2-3 automations they could use, and quoted the work. Two of three bought. Those two referred others. That's still the main pipeline — referrals from delivered work.

The second channel: I post in local business Facebook groups and on a small business subreddit. Not "hire me" posts — I post a short writeup of an automation I built (with client details removed) and say "happy to share how." That generates 2-3 inquiries per post. Most don't convert, but the ones that do are pre-qualified because they read the post and understood the value.

I also get some inbound from Upwork, but the rates there are compressed and the clients are price-shopping. I use it for filling gaps, not as primary pipeline.

## The honest limitation

Here's the part nobody puts in the YouTube thumbnail: **automation work is maintenance work.** APIs change. Zapier connections break. A client's CRM updates and suddenly the field mapping is wrong. I spend roughly 15-20% of my automation time on support and fixes for things I built months ago, often for clients who never bought a support plan.

I now sell a $75/month "automation care" add-on — monthly check, priority fixes, small tweaks. About 60% of clients take it. That recurring revenue is what makes this a real side business instead of a series of one-off projects. If you're considering this path, price the maintenance into your thinking from day one, or you'll end up with a portfolio of broken workflows and annoyed former clients.

## Getting started this weekend

If you want to test this, here's the fastest path I know:

1. Pick one repetitive task in your own life or current job. Build the automation for yourself. Document it.
2. Find one small business owner you know. Offer to automate one thing for free in exchange for a testimonial and permission to use it as a case study.
3. Use that case study to pitch the next three people. Quote $200-400. Deliver well. Ask for referrals.

You don't need a certification. You don't need a portfolio site. You need one working example and the ability to explain to a non-technical person why their Tuesday afternoon will be easier. That's the whole job.
