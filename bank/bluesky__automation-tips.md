# Automation tips

# Automation tips that actually stuck in my workflow

I've wasted more hours setting up automations than they've saved me. Most "productivity" automations are solutions looking for a problem. Here are the few that survived after the novelty wore off.

## 1. Text expansion for the boring stuff

I use Espanso (free, open source). Three snippets I type daily:

- `;sig` → full email signature
- `;addr` → my mailing address
- `;zoom` → my standing Zoom link

That's it. I tried expanding to 40+ snippets once. Couldn't remember any of them. Three is the sweet spot. The trigger character matters too — semicolon before the shortcut prevents accidental expansions mid-word.

## 2. A "downloads graveyard" cron job

Every night at 2 AM, a script moves files older than 14 days from `~/Downloads` into `~/Downloads/_archive/YYYY-MM`. I set this up 18 months ago and haven't touched it since. My Downloads folder used to be a 200-file mess. Now it stays under 30 files.

The script is 12 lines of bash. `find` with `-mtime +14`, then `mv`. Total setup time: 20 minutes. Worth more than any paid organizer app I've tried.

## 3. Email rules, ruthlessly

Not "smart" filters — dumb, explicit rules. Receipts → folder. Newsletters → folder. Anything with "unsubscribe" in the body but from a human → inbox (important exception). I have 11 rules total. Each one took 30 seconds to create and saves me the daily scan of "is this worth opening?"

## 4. Calendar blocks as automation

This sounds dumb but: I put "deep work" as a recurring 90-minute block on Tuesday and Thursday mornings, with notifications off. It's the only thing on my calendar that isn't a meeting with another human. Treating focus time like an appointment with a colleague is what finally made it stick.

## 5. The Make/Zapier trap

I built a beautiful Zapier chain once: new Stripe payment → create Notion page → Slack message → update spreadsheet. It broke silently for 6 weeks because of a field name change. I only noticed when a client asked why I hadn't followed up.

Lesson: if an automation has more than 3 steps, I now add a "heartbeat" — a daily ping to myself confirming it ran. Or I just don't build it. Two-step automations (trigger → action) are boring but they don't lie to you.

## The honest trade-off

Every automation I keep requires maintenance I'd rather skip. The cron job needs the archive folder to exist. The Espanso snippets need backing up. The email rules need pruning when a service changes its sender address.

My rule now: I only automate something if I've done it manually at least 10 times and it's genuinely annoying. Not "I could automate this" — "I'm tired of doing this." That filter has saved me from building dozens of automations that would've become technical debt.

What's the one automation you actually use every day?
