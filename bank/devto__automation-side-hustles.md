# Automation side hustles

# I Made $1,400 Last Month Selling Zapier Workflows I'd Already Built for Myself

Six months ago I realized I was solving the same boring problems for different clients: lead routing, invoice reminders, form-to-CRM sync, social-post scheduling. I'd already built the Zaps/Make scenarios. So I packaged them and sold them as templates. Here's exactly how I did it, what worked, and what didn't.

## Why automation templates sell

People don't buy "automation." They buy "stop doing this task manually." The closer your offer maps to a specific painful task, the easier the sale. "Automate your business" converts poorly. "Send a Slack alert when a Typeform lead scores above 80" converts well.

My best sellers so far:

- A Make (Integromat) scenario that watches a Gmail label, extracts invoice PDFs, and files them into Google Drive folders by vendor. Sells for $29.
- A Zapier multi-step Zap: Calendly booking → HubSpot contact + deal → Slack ping → reminder email 24h before. Sells for $39.
- A Playwright script + cron setup that scrapes competitor pricing pages daily and emails a diff. Sells for $49 (higher price because buyers fear maintenance).

## The actual build process

I treat each template like a tiny product, not a script dump.

**1. Pick one ugly manual task.** I keep a running note of tasks I've automated for myself or clients. Good candidates have three traits: repeated often, involves 2+ apps, and breaks rarely.

**2. Rebuild it cleanly.** My personal Zaps are messy — hardcoded IDs, personal API keys, leftover filters. I rebuild on a fresh account using placeholders and documented steps. This takes 2–4 hours per template.

**3. Write a setup doc, not just instructions.** Buyers are not engineers. I include: a 60-second video walkthrough, a step-by-step with screenshots, a troubleshooting section for the top 3 failure points, and a "what to do when X app changes its UI" note.

**4. Price by pain, not effort.** $29–$49 for no-code templates. $79–$149 for code-based (Python/Playwright) with maintenance notes. Underpricing kills trust; overpricing kills volume. I tested both.

## Where I sell

- **Gumroad** for the no-code templates. Zero friction, handles EU VAT, easy updates. I push updates by replacing the file; buyers get emailed automatically.
- **My own site** (static, built with Astro, hosted on Cloudflare Pages) for the code-based ones. Higher margin, but I handle support emails myself.
- **Not on marketplaces like Etsy.** I tried; support burden was high and pricing race-to-bottom. Might revisit for low-ticket only.

## Traffic strategy that actually worked

I didn't run ads. I wrote long-form posts in two places:

- **Reddit communities** where my buyers hang out (r/Entrepreneur, r/smallbusiness, r/automation). Not "buy my thing" posts — detailed writeups of the *problem* with the template mentioned once at the end. One post about invoice-filing automation drove 340 clicks and 11 sales.
- **YouTube** (unlisted-ish but searchable): 4–6 minute screen recordings of the build. Titles like "How I auto-file invoices from Gmail to Google Drive." Description links to template. These compound; my oldest video still gets 20 views/day.

Twitter/X I found low-ROI for this audience. LinkedIn worked for the B2B workflow templates.

## Support and maintenance (the hidden cost)

This is where it stops being passive. Every app ships UI changes. Zapier renames fields. Make changes module names. I budget ~3 hours/week updating templates and answering emails. The honest math: $1,400 revenue, ~$180 in platform fees + tooling, ~15 hours labor. Effective hourly is fine, not amazing — but it compounds and the assets are reusable.

## The one limitation I'd warn about

Buyers expect "set and forget." Automation is never set and forget. When a template breaks (and it will — usually an API field rename), buyers blame the product, not the platform. I now include a clear "maintenance expectations" section in every listing and offer a $9/mo update subscription for people who don't want to touch it. About 12% convert to the subscription. That recurring layer is what makes this a real side hustle rather than a one-off sale.

## My starter checklist

1. List 5 tasks you've automated for yourself this year.
2. Pick the one with the clearest before/after time savings.
3. Rebuild it on a clean account with placeholders.
4. Record a 60-second Loom.
5. Write a 1-page setup doc with 3 troubleshooting entries.
6. List on Gumroad at $29.
7. Post one detailed "how I solved X" writeup where your buyers read.

If the first template gets zero sales in 30 days, the problem is almost always the *title/description* (too generic) or the *platform choice* (wrong audience) — not the automation itself. Iterate on the listing before rebuilding the product.

## Final note

Don't start with a storefront of 20 templates. One good template, one good traffic channel, one support loop you can sustain. I see people build libraries before they've validated a single sale. Validate first, then scale.

If you want, I can share the exact Gumroad listing copy I use for the invoice-filing template — drop a comment. Happy to answer specifics.
