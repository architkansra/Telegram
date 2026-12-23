# Automation side hustles

# I Make Side Income Automating Boring Tasks for Small Businesses

Most small businesses do not need a custom app. They need the same spreadsheet, form, and email routine to stop eating two hours a day. That gap is where my automation side income comes from.

I started by fixing my own workflow: moving client intake data from a web form into a spreadsheet, then into a CRM, then into a follow-up email. Once I built it once, I realized every service business had a version of the same problem. A plumber, a tutor, a bookkeeper, a real estate agent — all of them were copying and pasting the same fields into different tools.

Today, my best projects are small, boring, and very specific. I automate one painful handoff at a time.

## The Stack I Actually Use

I keep the stack intentionally simple. Complex architecture turns a side hustle into unpaid maintenance.

- **Zapier** or **Make** for connecting SaaS tools without code
- **Google Sheets** or **Airtable** as the lightweight database
- **Typeform**, **Jotform**, or native website forms for intake
- **Gmail**, **SendGrid**, or **Mailchimp** for follow-up emails
- **Python** with `requests`, `pandas`, and `schedule` when an API behaves badly or I need data cleanup
- **Notion** or **ClickUp** when the client wants a simple dashboard

For most clients, I do not touch their main website. I build around it. That lowers risk and makes the project easier to quote.

## The Project Shape That Pays Best

My sweet spot is a "single handoff" automation.

Example: A cleaning company gets inquiries through its website. The owner manually copies names, addresses, service type, and preferred dates into a spreadsheet, then emails a confirmation. I replace that with one flow:

1. Form submission creates a row in Airtable.
2. Airtable formula normalizes the service type and flags missing fields.
3. Make sends an internal Slack or email alert to the owner.
4. A templated confirmation email goes to the customer.
5. If the customer selects "deep clean," a task is created in the owner's task manager.

That is not glamorous. It is also the kind of automation a business owner understands in five minutes. I charge **$400 to $1,200** for a build like that, depending on form complexity and how messy the existing data is. A clean version takes **3 to 6 hours**. A messy version can take **10 to 15 hours**, mostly because the client has three years of inconsistent spreadsheet data.

## Pricing Without Guessing

I do not price by the hour. Hourly pricing punishes me for getting faster and makes clients nervous about scope.

My usual structure:

- **Discovery and audit:** $75 to $150, credited toward the build if they proceed
- **Small automation:** $300 to $600
- **Multi-step workflow with cleanup and dashboards:** $900 to $2,500
- **Monthly maintenance:** $50 to $150 for monitoring, small fixes, and minor changes

The maintenance retainer is the quiet part of the income. A $75/month retainer is not exciting, but ten of them is meaningful, and they are usually low-effort if the original build was clean.

I always define what is not included. "Add a new form field" is included if it fits the existing logic. "Switch CRMs" is a new project. That sentence alone has saved me from scope creep more than any contract clause.

## How I Find Clients

I do not market as an "automation expert." That phrase means nothing to a busy owner.

I say: "I help service businesses stop copying form submissions into spreadsheets."

My best lead sources:

- Local business owners in Facebook groups asking about software
- Upwork and Contra for small integration jobs
- Referrals from bookkeepers and virtual assistants, who see the mess before anyone else
- Cold outreach to businesses with obvious intake friction, like a PDF form that must be emailed manually

When I cold outreach, I send a short loom-style message with one observed problem and one possible fix. I avoid long proposals. A good first message is five sentences:

> I noticed your contact form asks for service type, but your booking page still requires a manual email. I build small automations that move that data into your spreadsheet and send a confirmation automatically. If useful, I can audit the current flow for $100 and show you exactly what would change. No commitment beyond that.

That works better than promising "digital transformation."

## The Honest Trade-Off

The trade-off is maintenance. Automation is easy to sell and annoying to support.

APIs change. A field name in a form gets renamed. A client adds a new service category without telling me. Zapier tasks fail silently. A Google Sheet permission gets changed. The automation "breaks" in a way that looks like my fault, even when the client changed something upstream.

I handle this by building boring, observable systems. Every flow has:

- A log row with timestamp, source, status
