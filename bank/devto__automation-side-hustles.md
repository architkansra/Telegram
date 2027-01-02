# Automation side hustles

# The Automation Side Hustle That Actually Pays: Small, Boring Fixes for Small Businesses

My first attempts at selling automation were embarrassing. I pitched "AI-powered workflow transformation" to a 40-person logistics company and spent three weeks building a demo that nobody asked for. They never replied to my follow-up. The problem wasn't the technology. It was that I was selling ambition to people who had paperwork to file before 5 p.m.

What finally worked was the opposite approach: find one painful, repetitive task, fix it in a weekend, charge a few hundred dollars, and offer to maintain it for a monthly fee. This article is about that model, because it's the only automation side hustle I've run that produced predictable income without burning me out.

## Why Small Beats Clever

Small businesses don't need transformation. They need Tuesday to stop being chaotic. A dental office doesn't want a "digital transformation roadmap." They want the 90 minutes their receptionist spends copying insurance information from emails into their practice management software to disappear.

That task is boring, unglamorous, and extremely common. It also has three properties that make it ideal for a side hustle:

1. **The pain is recurring.** It happens every week, so the client feels it constantly.
2. **The process is rule-based.** If this field, put it there. No machine learning required.
3. **Failure is cheap.** If the automation breaks, a human can do the task manually that day. No one dies.

Clever automation—document classification, predictive routing, natural language interfaces—fails on all three counts. It takes months to build, requires expensive infrastructure, and when it breaks, the client blames you for "breaking their business."

## A Concrete Example: Invoice Intake

Let me walk through one project I did for a landscaping company. They received 60-80 invoices per month from suppliers, mostly as PDF attachments in a dedicated email inbox. An office manager printed them, typed line items into a spreadsheet, and filed the PDFs in a shared drive. Two hours a day, minimum.

The automation I built:

- **Trigger:** A Google Workspace filter labels incoming emails to `invoices@` and moves them to a folder.
- **Extraction:** A Python script running on a $5/month VPS uses `pdfplumber` to pull vendor name, invoice number, date, and line items. For the two vendors who send scanned images instead of text PDFs, I routed those through Tesseract OCR with a confidence threshold check—if extraction confidence drops below 70%, the invoice gets flagged for manual review instead of silently failing.
- **Output:** Parsed data lands in a Google Sheet via the Sheets API. The original PDF gets renamed with a consistent convention (`VendorName_InvoiceNumber_Date.pdf`) and moved to a Google Drive folder.
- **Notification:** A Slack webhook posts a summary to the office manager's channel: "3 invoices processed, 1 flagged for review."

Total build time: about 14 hours across a weekend. Tools cost: $5/month for the VPS, nothing else. I charged $600 for the build and $75/month for maintenance and monitoring.

That's not life-changing money. But I built three of these in a quarter, and two years later, two of those clients still pay the monthly fee. The third fired me after four months because their office manager quit and the new one didn't trust automation—honest outcome, and I'll come back to that.

## The Stack I Actually Use

I've tried a lot of tools. Here's what stuck:

- **For simple trigger-action workflows:** Make (formerly Integromat). Zapier works too, but Make's pricing scales better once you exceed 1,000 operations per month, and its visual router handles branching logic without convoluted filter steps.
- **For anything needing custom logic:** Python on a small VPS. I use DigitalOcean's basic droplet. Flask for any webhook endpoints, `requests` for API calls, `pandas` when the data needs cleaning before output.
- **For the client-facing surface:** Google Sheets and Airtable. Clients already understand spreadsheets. Airtable is better when you need relational data or a nicer UI, but Sheets wins on "I don't need to teach anyone anything."
- **For scraping or browser automation:** Playwright, not Selenium. Playwright's auto-waiting alone has saved me dozens of hours of debugging flaky tests. Apify is worth paying for when you need managed proxies or scheduling without maintaining a server
