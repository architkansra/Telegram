# Automation tips

# 4 automation rules I actually follow

I automate about 12 tasks a week with n8n and a cron job. Three rules keep it from breaking:

1. Every flow has a manual fallback written in a comment at the top. If n8n goes down, I run the same steps by hand in under 5 minutes.
2. I only automate tasks that fire more than 3x per week. Below that, the setup time never pays back.
3. Each flow logs to a single Google Sheet row: timestamp, input, output, status. When something fails, I see it the next morning instead of a client complaining.

The trade-off: I spend roughly 40 minutes a week maintaining flows that save me about 6 hours. That's a good deal, but only because I capped the list at 12. Past that, debugging time eats the savings and I start ignoring the alerts.
