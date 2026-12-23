# Automation side hustles

# How I Earn Side Income Automating Other People's Boring Work

The first client paid me $400 to connect a Shopify store to a Google Sheet and send a Slack alert when inventory dropped below a threshold. It took me four hours. That ratio is why automation freelancing has been my steadiest side income for years.

I do not build apps or design brands. I move data between tools so owners stop copy-pasting. Most small businesses run on six to ten SaaS products that do not talk to each other, and someone is always updating a spreadsheet by hand. That gap is the product.

## What the work actually looks like

A typical engagement follows the same shape:

1. **Audit (30-60 minutes, free).** I ask the owner to walk me through one repetitive task. I record the screen. I note every field, every click, every "then I email this to...".
2. **Map (one page).** Trigger → data source → transformations → destination → notification. If I cannot draw it on one page, the scope is too big.
3. **Build in a sandbox.** I use test data and a test account. I never touch the live sheet until the owner reviews a video.
4. **Handoff with a runbook.** A one-page doc: what it does, what breaks it, who to email, how to pause it.

The deliverable is rarely code. It is a Zap, a Make scenario, or an n8n workflow plus documentation. The documentation is what justifies the price.

## Tools I actually use

- **Make (formerly Integromat)** for complex branching logic and error handling. Roughly $15/month on a paid tier, and I resell the capacity to clients at cost plus markup.
- **Zapier** when the client already has an account or needs a simple two-step flow. I charge a setup fee and let them pay Zapier directly.
- **n8n** self-hosted on a $6 VPS for clients with privacy concerns or high volume. One-time setup fee is higher; running cost is near zero.
- **Google Sheets + Apps Script** for clients who will not pay for another tool. Free, but I warn them about script timeout limits (six minutes per execution).
- **Airtable** as a lightweight database when the client has outgrown Sheets but is not ready for a real backend.

I keep a personal library of templates: order notification, lead routing, invoice follow-up, review request, inventory sync. Each new client starts from a template, which is why a $400 job still takes four hours instead of sixteen.

## Pricing that has held up

I quote in three tiers, all fixed price, never hourly:

- **$250-$400:** Single workflow, one trigger, one destination, no branching.
- **$600-$1,200:** Multi-step with conditions, deduplication, and a retry on failure.
- **$1,500-$3,000:** A small system: three to five connected workflows plus a dashboard in Sheets or Airtable.

Retainers of $50-$150/month cover monitoring and small tweaks. That recurring line is what turns a side hustle into predictable money.

I ask for 50% upfront and the rest on delivery. I learned this after two clients ghosted on the final payment. The policy is in my quote email in bold, and nobody has pushed back.

## How I find clients

Cold outreach works, but only with proof. My best channel is a short Loom video: I record myself fixing a real problem on my own test account, then send it to a business owner with one line—"I noticed your store does X by hand; here is how I would automate it." Reply rates beat any templated pitch I have tried.

I also get referrals from bookkeepers and virtual assistants. They see the manual work first. I pay a 10% referral fee on the first invoice and have never had a dispute.

## The honest trade-off

The money is good per hour, but the hours are lumpy and the work is invisible. Clients do not see a finished website or a logo; they see "things just happen now," which is hard to celebrate. When a workflow breaks at 2 a.m. because an API changed a field name, I am the one who gets the angry message, and the retainer rarely covers the real cost of that fix. I now build a buffer into every retainer and write explicit "supported APIs" lists so scope creep has a boundary.

## A starter checklist

- Pick one niche (ecommerce stores, coaches, or local service businesses) and learn its common tools.
- Build three demo workflows on your own accounts and record Loom walkthroughs.
- Write a one-page runbook template you can fill in per client.
- Set fixed prices and 50% upfront in writing before any work starts.
- Keep a log of every API field change you encounter; it becomes your debugging playbook.

Automation is not passive income. It is leveraged income: you charge for the system once and maintain it lightly. That distinction matters, because anyone selling it as "set and forget" is setting you up to lose clients. Build it well, document it honestly, and the repeat work stays small.
