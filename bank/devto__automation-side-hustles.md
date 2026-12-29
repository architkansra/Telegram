# Automation side hustles

# How I Sell Small Automations as a Side Hustle

I started selling small automations after I built one to move form submissions from my website into a spreadsheet and send me a Slack notification. A friend saw it running and asked if I could do the same for his consulting intake. I charged him four hundred dollars. That was my first paid automation project, and it taught me that small businesses will pay to remove repetitive manual work even when the fix is simple.

I do not build enterprise platforms. I sell bounded, fixable automations that solve one painful task. The ones that sell most reliably for me are:

- Moving web form submissions into a CRM or spreadsheet and alerting the owner
- Pulling line items from PDF invoices and pushing them into accounting software
- Cross-posting new blog entries or RSS items to social accounts
- Sending follow-up emails to customers who abandon a checkout
- Syncing appointment bookings between a calendar and a project board

My stack is intentionally boring. I use Make.com for visual scenario building, Airtable or Google Sheets as the lightweight database, Gmail API or SendGrid for email, Slack webhooks for notifications, and Python with BeautifulSoup or Requests when I need to scrape a site that has no API. I keep monthly tool costs under fifty dollars per client project by using free tiers where possible and upgrading only when volume requires it.

Pricing is flat-fee plus optional maintenance. A simple two-step scenario usually costs between three hundred and six hundred dollars to build. A multi-step workflow with conditional logic, error handling, and a custom dashboard runs eight hundred to fifteen hundred dollars. I offer maintenance at fifty to one hundred fifty dollars per month per automation, which covers monitoring, API credential refreshes, and small adjustments. Most clients take the maintenance option because they do not want to debug a broken connection themselves.

Finding clients happens through three channels. First, I answer posts on niche job boards where business owners ask for help with "data entry" or "copy-paste work"—those are automation leads in disguise. Second, I reach out directly to owners of small service businesses, such as cleaning companies, accounting firms, and boutique agencies, pointing out one manual task I can remove from their week. Third, referrals from past clients who tell other owners that I stopped their manual data entry.

Here is a concrete example of a build I delivered recently—not "recently" in the news sense, but as a standing case study. A local cleaning business wanted new booking form entries added to Airtable, a confirmation email sent to the client, and a Slack message pinged to the owner. I connected the form webhook to Make, mapped the name, email, address, and service date fields into Airtable, used an email module to send a templated confirmation, and added a Slack module to notify the owner. Total build time was about six hours. I charged seven hundred dollars and now bill ninety dollars a month to keep it running.

The honest limitation is that automations are not set-and-forget. APIs change, third-party services update their authentication, and a single broken connection can stop a client's workflow. I spend roughly one hour per week across my client base checking logs and fixing small breaks. If you hate maintenance or want completely passive income, this model will frustrate you. The trade-off is that clients pay for reliability, not just the initial build, so the recurring revenue makes the upkeep worthwhile.
