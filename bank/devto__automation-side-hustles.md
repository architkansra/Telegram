# Automation side hustles

# How I Turned Repetitive Work Into a $1,200/Month Automation Side Hustle

I automated my own job first. Then I automated other people's jobs. That's the whole origin story of my side income, and it's less glamorous than it sounds.

## The Boring Beginning

About three years into a marketing ops role, I noticed I was spending roughly six hours a week doing the same sequence: pull leads from a form, enrich them in a spreadsheet, push them into the CRM, send a Slack notification, log it in a tracker. Every week. Same steps. I built a single Zapier workflow in an afternoon. It took the task from six hours to zero. My manager noticed the throughput increase before she noticed I'd stopped doing the manual version.

That's when the idea landed: every small business has a version of this spreadsheet-to-CRM dance happening in a corner of their operations, and the owner usually just accepts it as "how things are."

## What "Automation Side Hustle" Actually Means

People use the phrase to mean three different things, and only one of them is a real business.

**Selling templates.** Zapier and Make both have template marketplaces. I've published a handful. Revenue is lumpy and small — my best month was $80, my worst was $4. It's passive in the sense that you build once, but discovery is essentially nonexistent. I treat it as a bonus, not a plan.

**Building workflows for clients.** This is the real one. A client describes a painful manual process, you map it, build it, test it, document it, hand over ownership. You charge a project fee plus an optional retainer for maintenance. This is where the $1,200/month comes from.

**Automating lead gen or outreach.** This is the one I'd gently warn you away from. Scraping plus automated outreach at scale is a deliverability and compliance headache, and the market is saturated with people selling "10,000 leads in a week" packages. I did this for one client. The results were mediocre and the inbox landed in spam. I don't offer it anymore.

## The Path That Works: Client Workflows

Here's the concrete version of how I run it.

**Finding clients.** I don't run ads. I post short screen recordings on LinkedIn showing a before/after of a workflow — "here's a 90-minute process compressed to 90 seconds." About one in thirty viewers messages me. I've also gotten clients from Upwork, but only by targeting search terms like "Zapier," "Make," "automation," not generic VA work.

**Scoping.** The first call is thirty minutes and I ask them to walk me through the process while sharing their screen. I record it with permission. I'm looking for three things: does it have a trigger (something starts it), does it have a clear end state, and is the data structured enough to move between tools. If any of those three is missing, I decline the project or scope a smaller version.

**Pricing.** I charge $300–$800 per workflow depending on complexity, plus $50–$150/month for monitoring and fixes. A typical month for me looks like two new builds and four retainers. The retainers are the part that compounds — builds are feast-or-famine, retainers are what make the income boring in the good way.

**Build.** I use Make for anything with branching logic and Zapier for simple linear flows. n8n when a client wants self-hosted and has technical staff. I build in a test environment, run it ten times with real data, then ship.

**Handover.** This is the step most people skip and it's why clients churn. I record a Loom walkthrough, write a one-page doc with the trigger, the steps, the failure points, and what to do when it breaks. I also set up error notifications to a Slack channel or email.

## A Real Example

A bookkeeping firm had three staff members manually entering invoice data from PDFs into QuickBooks, then emailing a summary to the client. About twelve hours a week across the team.

I built: an email parser (Make's built-in module) extracts invoice fields, validates against a regex, creates the QuickBooks entry via API, and sends a Slack summary to the account manager. Total build time: about seven hours including testing. I charged $650 plus $75/month.

They saved roughly forty hours a month. The math on that is obvious and it's the only reason the sale was easy.

## The Honest Trade-off

Here's the part I don't see mentioned in the "automation income" content online.

You are not selling automation. You are selling trust in a system the client doesn't understand. When it breaks — and it will break, because APIs change, rate limits shift, someone renames a column in a spreadsheet — you are the person they call. The retainer covers this, but emotionally you are on call for other people's boring problems. If a client's lead flow stops at 2 a.m. because Zapier's task limit reset, that's your problem until you've trained them to check the dashboard first.

The trade-off is real: the income is recurring but so is the low-grade anxiety. I handle it by writing monitoring into every build and by being explicit with clients that I am not a 24/7 helpdesk. Some still text me on weekends. I don't answer, and the ones who stay are the ones who respect the boundary.

## If You Want to Start

Pick one tool and go deep. Make is cheaper and more powerful; Zapier is easier to sell because clients have heard of it. Automate something in your own life or job first — you'll need the story. Then find three small businesses with an obvious manual process and offer to build it for free in exchange for a testimonial and a case-study recording. That's how I got my first three paying clients.

Don't buy courses. The platforms have free academies. The skill is in scoping, not in the tool.
