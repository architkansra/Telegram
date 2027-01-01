# Automation tips

# The Ten-Times Rule for Automating Online Earnings

I automate exactly three things in my online-earning system: lead capture, follow-up, and payout tracking. Everything else stays manual until it proves it can handle volume.

Here is the stack I use:

1. Typeform for intake. It sends submissions to Google Sheets through Zapier.
2. A three-email sequence in ConvertKit that triggers when a new row appears in that sheet.
3. A Stripe export to a second sheet that flags failed payments so I can chase them manually.

My rule is simple: if a task repeats more than ten times a week and follows the same logic every time, I automate it. If it happens fewer than ten times, I do it by hand. That keeps my total maintenance time under two hours a week.

The honest trade-off is that automation hides errors. A broken Zap can send the wrong welcome email to fifty people before I notice, and cleaning up the mistake takes longer than doing the work manually would have.

No custom code. No AI agents. Just a sheet, a trigger, and a limit.
