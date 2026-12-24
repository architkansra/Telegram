# Automation side hustles

# Automating Income: A Practitioner's Side Hustle Playbook

I first stumbled into automation while trying to stop manually copy-pasting job listings from one board to another. What started as a weekend script turned into a small, recurring income stream that still runs in the background months later. If you’re comfortable with a basic script or a no-code workflow, automation side hustles are one of the most sustainable ways to trade setup time for ongoing returns without trading hourly hours.

### The Model That Worked for Me

I built a simple “content curation” system. Every morning, a lightweight script checks a handful of niche RSS feeds, filters posts by keyword, formats the results into a clean HTML email, and drops it into a mailing list via an SMTP relay. No paid advertising, no audience building—just a regular delivery people can subscribe to.

**Tools I used (all still functional, no vendor lock-in):**
- **Python** with `feedparser` for RSS parsing
- **Jinja2** for email templating
- **SMTP** via Gmail’s free relay or a cheap SendGrid tier for higher volume
- **GitHub Actions** for scheduling (free tier, cron-compatible)

The whole pipeline is under 40 lines of code. I set the schedule once, and it executes automatically. The recurring cost is near zero; the only “maintenance” is occasionally adding a new feed or adjusting a filter.

### Concrete Steps (Evergreen, No Dates)

1. **Pick a narrow niche.** Job listings, local event roundups, price alerts for a specific product category, or daily coding challenges. The narrower, the easier to filter and the more valuable the output.
2. **Set up the data pull.** Use a free RSS feed or a public API that offers JSON output. Write a short script that fetches the data, applies your filter logic (keywords, date ranges, source exclusions), and stores the results.
3. **Format for delivery.** Design a minimal HTML template. Keep it fast-loading and mobile-readable. I use inline CSS and a one-column layout—it’s been the same since I launched.
4. **Choose a delivery method.** SMTP is the most universal. If you want higher reliability or tracking, a free SendGrid account or Mailgun’s free tier works without locking you into a platform.
5. **Automate the run.** A cron job, a GitHub Actions workflow, or even a cheap VPS with a systemd timer will keep it running. The key is one-time setup; after that, it’s invisible.
6. **Add a signup path.** A simple Google Form, a TinyLetter link, or a static HTML page with an email input field that adds subscribers to a list you control. I’ve used both TinyLetter and a self-hosted Mailman list—both work, no recurring fees.

### Numbers I’ve Seen (and You Can Too)

- **Setup time:** ~3 to 6 hours the first time, mostly hunting for the right feed and debugging the filter.
- **Ongoing time:** <15 minutes a month, usually just to swap in a new feed or adjust a keyword.
- **Typical return:** $50 to $200/month depending on list size and monetization (affiliate links in the footer, sponsorship slots, or a paid “premium” edition for a small, engaged subset).
- **Scalability:** You can run 3 to 5 of these in parallel on the same infrastructure, each targeting a different niche, without adding proportional work.

### The Honest Trade-Off

The upfront time investment is real. If you’re looking for income tomorrow, this isn’t it. The value comes from the fact that once the pipeline is live, it continues regardless of whether you’re on vacation, sick, or focused on another project. The trade
