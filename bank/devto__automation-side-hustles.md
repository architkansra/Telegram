# Automation side hustles

# I Turn Small, Boring Business Tasks Into a Side Hustle With Automation (Here's the Playbook)

Most people chase side hustles that require an audience. I don't have one. What I have is a folder of Zapier flows, a Make.com account, and a list of businesses drowning in copy-paste work.

My whole model is simple: find a manual task that costs someone 5–10 hours a week, automate it, charge a flat build fee plus a small monthly retainer. No content creation, no personal brand, no waiting for algorithms to like me.

Here's exactly how it works.

## The tasks nobody wants to automate (but will pay for)

I don't touch anything flashy. The money is in the boring stuff:

- A real estate agent manually copying new leads from a form into a CRM, then texting them. Two hours a day.
- A bookkeeper downloading bank CSVs and reformatting them to match their accounting tool's import template. Four hours a week.
- A small e-commerce store owner copying order details into a Google Sheet for their fulfillment partner. Every single morning.

These are invisible tasks. The owner doesn't think of them as "automation problems." They think of them as "just how we do things." That's your opening.

## How I find the first client

I skip cold email. It's a numbers game and I don't have the patience.

Instead, I look for businesses with a specific fingerprint: a one-to-three person operation, an active social media presence, and a website with a contact form that clearly isn't integrated with anything else. If the form goes to an inbox and someone replies by hand, that's a candidate.

My outreach is one message, usually on LinkedIn or via the contact form itself:

> "I noticed your contact form and your booking calendar don't seem to talk to each other. I build small automations that connect tools like that. If you'd like, I can record a 3-minute video showing what I'd automate and what it would save you. No charge for the video."

That's it. The video is the pitch. I use Loom, show their actual form, walk through the proposed flow, and state a price. Roughly one in four of these gets a "let's do it."

## The stack I actually use

I keep tools to a minimum so I'm not debugging six platforms at 11pm.

- **Make.com** for anything with branching logic, multiple apps, or data transformation. Cheaper per operation than Zapier and the scenario builder is visual enough to share with clients.
- **Zapier** when the client already has an account and wants something simple and stable. I charge a premium for Zapier work because their pricing is aggressive and the client owns the bill.
- **n8n** (self-hosted) for clients with volume or privacy concerns. One client processes ~4,000 records a week; running that on Zapier would cost more than my retainer.
- **Airtable** as the glue database when a client has no real CRM. I've built three "CRMs" this way for under $50/month total.

I do not touch custom code unless Make can't handle it. When I must, it's a single Python script on a cheap VPS, triggered by a webhook. I learned that lesson after maintaining a Node app for a client who then couldn't find anyone else to touch it. Keep it maintainable by a stranger.

## Pricing that doesn't make me hate my life

I tried hourly. It punished me for being fast.

Now I price by outcome:

- **Build fee:** $300–$900 depending on number of apps and complexity. A two-app "form to CRM plus auto-reply email" is the $300 end. Multi-branch approval flows with error handling land near $900.
- **Monthly retainer:** $40–$120 for monitoring, small tweaks, and handling the inevitable moment a third-party API changes and breaks something. (This always happens. Plan for it.)
- **One revision round** included in the build fee. Anything beyond that is a change request at $75/hour.

The retainer is where the real business is. A client paying $80/month for two years is worth more than a $900 build, and I only have to answer the occasional "can we add this field?" email.

## The build process I repeat every time

1. **Map the process on paper first.** Before touching any tool, I write out every step, every decision point, every failure mode. I ask the client to walk me through it twice, on a call, while screen-sharing. The second walkthrough always reveals something the first didn't.
2. **Build the happy path only.** Get data flowing end to end. Don't add error handling yet.
3. **Add the unhappy paths.** What if the email is blank? What if the API times out? What if someone submits twice? This is 40% of the work and where most automations die in production.
4. **Run it in parallel for a week.** The client keeps doing the manual process while the automation runs alongside. Compare outputs. Fix discrepancies.
5. **Cutover with a rollback plan.** I keep the manual process documented for 30 days in case we need to revert.

## One honest limitation

Automations rot. APIs change, fields get renamed, services shut down, and the client's business processes drift. An automation I built 18 months ago for a client broke three times last year — twice because the client changed their form fields without telling me, once because a vendor deprecated an endpoint with two weeks' notice.

This is why the retainer matters, and it's also why I cap how many active clients I take. At around 12 active retainers, I'm spending a real chunk of my week on maintenance rather than new builds. I've stopped taking on new clients twice now to catch up on technical debt across existing flows. If you want this to stay a side hustle and not become a full-time support job, you have to be willing to say no.

## The numbers, honestly

After about 18 months of doing this part-time (evenings and one weekend morning), I have 11 active retainers averaging $70/month, plus roughly two new builds per month.
