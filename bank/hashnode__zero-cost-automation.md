# Zero-cost automation

# How I Run My Solo Business on $0/Month Automation

My first automated workflow cost me nothing but a Saturday afternoon and a migraine from Google Apps Script error messages. It emailed a templated PDF proposal to anyone who filled out a contact form, logged the lead in a spreadsheet, and reminded me three days later if I hadn't replied. That single script replaced roughly four hours a week of copy-paste busywork, and it has run ever since without a subscription.

Zero-cost automation is not a trick. It is a discipline: you trade money for time, and you accept tighter limits in exchange for a $0 invoice. Below is the exact stack and the three workflows I rely on, plus the one place where "free" finally stops being free.

## The stack I actually use

- **Google Forms + Sheets + Apps Script** — the backbone. Free with any Google account. Apps Script runs server-side, so nothing needs to stay open on my laptop.
- **Make (free tier)** — 1,000 operations per month across two active scenarios. Enough for low-volume lead routing.
- **n8n, self-hosted** — open source. I run it on an Oracle Cloud "Always Free" compute instance, which costs $0 and gives me a persistent server with 1 OCPU and 1 GB RAM. This is where I put anything that exceeds Make's limits.
- **GitHub Actions** — free minutes on public repositories. I use it for scheduled jobs: nightly backups and a weekly digest.
- **Telegram Bot API** — free. My notification channel for anything that needs my attention.
- **Calendly free tier** — one event type, enough for discovery calls.

Nothing here requires a credit card to start. Two of these (Oracle and GitHub) do ask for a card on file for verification, but neither has charged me.

## Workflow 1: Lead capture that emails me before the prospect finishes typing

1. A Google Form collects name, email, and project type.
2. On submit, an Apps Script `onFormSubmit` trigger fires.
3. The script writes a row to a Sheet, composes a reply from a template in a second Sheet tab, and sends it via `MailApp.sendEmail` with the prospect's address in BCC to my inbox.
4. A second function, triggered daily at 9am, scans the Sheet for rows older than three days with status "open" and sends me a Telegram message listing them.

The whole thing is about 60 lines of JavaScript. The trick is storing the email template in a Sheet tab rather than hardcoding it — I can edit wording without redeploying code.

## Workflow 2: Invoice follow-up without nagging manually

1. Stripe fires a `invoice.payment_failed` webhook to an n8n workflow.
2. n8n waits 48 hours using a built-in Wait node.
3. It checks the invoice status again via the Stripe API. If still unpaid, it sends a polite follow-up through Gmail with the original invoice link.
4. A second branch, triggered at 14 days, posts a Telegram alert to me so I can decide whether to pause work.

Make could handle this too, but the 48-hour wait plus the retry logic eats operations fast. n8n on my free instance has no per-run meter, so timing-heavy flows live there.

## Workflow 3: Nightly backup of everything I would cry over losing

1. A GitHub Actions cron job runs at 02:00 UTC daily.
2. It exports my Google Sheets via a small
