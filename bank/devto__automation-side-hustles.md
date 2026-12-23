# Automation side hustles

# I Built a $4k/Month Automation Side Hustle Using Only Tools I Already Knew

Three years ago I was spending my evenings manually copying rows between spreadsheets for a friend's e-commerce store. Twenty hours a week. Mind-numbing. One night I wired up a Zapier flow that did the same job in forty seconds and then watched his reaction when I showed him the log. He asked what I'd charge to do this for other people. That question turned into a side business that now pays roughly four thousand dollars a month, part-time, on top of my day job.

This is how I got there, what actually worked, and where I'd tell a beginner to start.

## What I Actually Sell

I don't sell "automation" as a vague service. I sell one specific outcome: moving data from place A to place B without a human touching it, reliably, every time. The buyers are small business owners who hate their own spreadsheets. A realtor who manually types new Zillow leads into a CRM. A bookkeeper who downloads bank CSVs and reformats them. A coach who pastes Calendly bookings into a welcome email sequence by hand.

My pricing is flat-fee per build, not hourly. A simple two-app sync (say, Typeform to Google Sheets with a filter) runs $250. A multi-step flow with branching logic, error handling, and a Slack alert costs $600 to $900. Maintenance retainers are $50 to $150 per month, and about sixty percent of clients take one. That recurring layer is what made the income predictable instead of lumpy.

## The Stack I Use (and Why)

I resisted learning to code for the first two years because I didn't need it. The tools that carry ninety percent of my revenue:

- **Make (formerly Integromat)** for complex flows with routers, filters, and error paths. I prefer it over Zapier for anything with more than three steps because the scenario canvas lets me see the whole logic at once.
- **Zapier** for clients who want something simple and familiar, or who already have an account. Faster to build, harder to debug.
- **n8n** (self-hosted on a $5 DigitalOcean droplet) for clients with privacy concerns or high volume, and for my own internal tools. Free to run, steep learning curve.
- **Airtable** as a lightweight database when a client doesn't have a real CRM.
- **Google Apps Script** for the edge cases: custom email formatting, PDF generation, anything that needs actual logic.

I added Python and the requests library in year two, after losing a contract because a client needed to parse an undocumented API. That took about three weekends of focused study. I'm not a developer. I just know enough to read a JSON response and write a loop.

## Finding Clients (the Part Everyone Skips)

I didn't build a website for the first eight months. My first three clients came from a single Reddit comment in r/smallbusiness where someone complained about manually copying Shopify orders into QuickBooks. I DM'd them, offered to build it for $200, and delivered in two days. They referred two others.

After that I did two things consistently:

1. **Cold outreach with a free audit.** I'd find a business with an obvious manual process (check their job postings for "data entry" or "admin assistant" roles), record a two-minute Loom showing exactly how I'd automate it, and send it. Reply rate was around twelve percent. Not huge, but each close was worth $400+.
2. **A niche.** I focused on e-commerce sellers using Shopify plus QuickBooks, because the integration is always slightly broken and the clients have money. Being the person who knows that specific bridge is worth more than being a generalist.

I stopped doing broad freelance platform bidding after the first month. The race-to-the-bottom pricing there made me miserable.

## The Build Process That Keeps Me Sane

Every project follows the same shape, and I refuse to deviate because scope creep killed my first six months.

1. **Discovery call (15 min).** I ask them to walk me through the exact manual process, screen share required. I record it.
2. **Written spec.** Two paragraphs: input, output, trigger, error handling. They approve it in writing before I touch anything.
3. **Build in their accounts, not mine.** This matters. If I build in my own Zapier workspace, I become a permanent dependency and support nightmare.
4. **Test with real data.** Never dummy data. Dummy data lies.
5. **Handover Loom + one maintenance month included.** After that, retainer or goodbye.

The spec approval step is the one that saves me. Clients will casually ask for "just one more field" mid-build. With a signed spec, I can say yes, that's $75, and they usually decide they don't need it.

## The Honest Limitation

Here's the trade-off nobody advertises: automation work is front-loaded with client education, and some clients are not automatable. About one in five prospects I talk to has a process so chaotic, so full of exceptions and judgment calls, that automating it would cost more than it saves. I've learned to say no early, because a bad-fit project turns into unlimited support emails and a refund threat. My rule: if they can't describe the process in a linear sequence of "if X then Y," I decline. That single filter probably doubled my effective hourly rate.

The other reality: tools break. APIs change, auth tokens expire, a vendor updates a field name. I keep a monthly "check" task for each retainer client, which is unglamorous, recurring work that doesn't scale. If I ever want to grow past solo, that maintenance layer is the thing I'd have to hire or productize first.

## Where I'd Start Today

If I were beginning again with zero clients: pick one tool (Make, probably), pick one niche (pick something you already understand from your day job), build one automation for yourself or a friend for free, record the whole build as a Loom, and send that Loom to ten businesses in that niche. Don't pitch a service. Pitch a finished thing they can see working. The first paid client almost always comes from proof, not promises.

Start with the boring problems. The sexy AI stuff is crowded. Nobody is competing for "move my Typeform responses into the right Airtable view," and that job pays fine.
