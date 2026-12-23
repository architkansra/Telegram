# Automation side hustles

# I Make Money Selling Boring Automations to Small Businesses

I do not build apps. I build scripts that move data from one place to another and email someone when it breaks. That is the whole job. It took me about eighteen months to turn that into a steady side income, and most of the money came from work that looked unimpressive on paper.

## What I actually sell

A typical client owns a business with five to thirty employees. They have a CRM, an invoicing tool, a spreadsheet or two, and a person who copies numbers between them every Friday. My pitch is simple: I make that Friday disappear.

I sell three kinds of automations, in roughly this order of difficulty:

1. **Data sync.** When a new contact lands in their form tool, create a customer record in the CRM, add a row to a Google Sheet, and notify a Slack channel. Takes me two hours to build. I charge a flat fee.
2. **Report generation.** Every Monday morning, pull last week's orders from their store API, summarize revenue and top products, and email a formatted report to the owner. Takes half a day.
3. **Document processing.** Read incoming invoices from an email inbox, extract vendor name, amount, and date, and push them into accounting software. This one is harder and pays more, because the inputs are messy.

I do not sell "AI solutions" or "digital transformation." Those words make small business owners suspicious and they make me overpromise.

## My stack

I keep the tool list short so I can debug fast:

- **Make.com** for most visual workflows. The free tier covers testing; paid plans start low enough that I pass the cost through to clients as a line item.
- **Python** with `requests`, `pandas`, and `beautifulsoup4` when the visual tools cannot reach an API or when I need custom logic. I host scripts on a cheap Linux VPS.
- **n8n** self-hosted on the same VPS for clients who want data to stay on a server they control.
- **Stripe** for invoicing. **Calendly** for discovery calls. **Notion** for documentation I hand over at the end.
- **Uptime Kuma** to ping my own endpoints. If a client's automation dies silently, I want to know before they do.

I avoid Zapier for client work. It is excellent, but at scale the task-based pricing eats the margin on a project where I am charging a few hundred dollars flat.

## How I price

I use three models, and I am honest about which one fits.

- **Flat fee for setup.** A two-hour sync costs me little, but the value to the client is not two hours. I charge based on hours saved per month, not hours I spent. A Friday task that takes an employee four hours a month is worth hundreds of dollars a year to eliminate. I price accordingly.
- **Monthly retainer for monitoring.** Ten to thirty dollars a month per automation, depending on how often it runs and how fragile the upstream API is. This is where the recurring income lives. I tell clients upfront that APIs change and someone has to watch them.
- **Hourly only for discovery and audits.** I charge a fixed hourly rate to map their processes before committing to a build. This filters out clients who are not serious and protects me from underestimating.

I do not do revenue share. It sounds clever and it makes the math complicated for both sides.

## Finding clients

My first five clients came from a single tactic: I asked a local bookkeeper who I owed a favor. Bookkeepers see every manual process in a business. She sent me two clients in a month, and both sent me more.

After that, I did three things consistently:

- I posted in local business Facebook groups with a specific offer: "I will automate one repetitive task for $X. If it does not save you at least five hours a month, you pay nothing." The guarantee cost me one free project in two years.
- I answered questions in industry forums without pitching. People Google their problem, find my answer, and email me.
- I sent short, ugly Loom videos to prospects showing a working prototype built from their own public data. Not slides. A screen recording of their actual spreadsheet talking to their actual CRM. This converted far better than any landing page I tried.

Cold email worked poorly for me until I narrowed it to one niche and wrote like a human. Generic automation pitches get ignored. "I noticed your quote form emails you a PDF and you retype it into QuickBooks. I built a thing that does that. Want a two-minute video?" got replies.

## A concrete example with numbers

A landscaping company sent me their quote process. A customer fills out a web form. An office worker prints the email, types the details into QuickBooks, creates a job in their scheduling app, and texts the crew lead. Forty-five minutes per quote, roughly sixty quotes a month.

I built the flow in Make: form submission triggers a QuickBooks invoice draft, a job in the scheduling tool, and a formatted text to the crew lead via Twilio. Total build time: six hours, spread over two weeks because I was cautious about the QuickBooks sandbox. I charged a flat setup fee and a small monthly monitoring fee. The client saved roughly forty-five hours a month of office time. Even at a modest hourly rate for that employee, the automation paid for itself inside the first month. I have now maintained it for over a year with two minor fixes when their scheduling app changed an endpoint.

## The honest limitation

Here is the part I do not put in the pitch deck. Upstream APIs change without warning, and half my monitoring alerts are false positives. I once spent an entire Saturday rebuilding a client's invoice flow because QuickBooks deprecated a field with two weeks' notice. The retainer money does not cover that kind of firefighting. If you build these for a living, you need a tolerance for being on call for someone else's business, and you need to write contracts that state clearly that you maintain the integration, not the underlying software. I also learned to charge more for anything touching accounting, because the cost of being wrong is not just time. It is a client's books.

## Where to start

Pick one niche. Learn one visual automation tool well enough to build and debug without tutorials. Find five business owners who do the same repetitive task every week, and ask to watch them do it once. Build the automation for the first one free, with their permission to use it as a case study. Charge the next four. Document everything as if you will forget how it works in six months, because you will. Keep the tool list short. Answer your phone when something breaks, because that is the actual product.
