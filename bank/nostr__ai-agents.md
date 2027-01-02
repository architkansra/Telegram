# AI agents

# I Run a Small AI Agent That Triages My Inbox

I started with one boring job: read new support emails, label them urgent, normal, or spam, and draft a reply in my voice. The agent is a plain Python script, not a framework.

It polls an IMAP inbox, uses a small hosted model through an API, and costs about $4 per month for roughly 1,200 emails. The pipeline is simple:

1. Fetch unread emails with `imaplib`.
2. Strip HTML and keep the subject plus the first 500 characters of the body.
3. Send a prompt that classifies the email and drafts a reply. Temperature is set to 0.2.
4. Store the result in SQLite using the email ID as the key.
5. If the label is urgent, send a message to a Slack webhook.
6. Append the draft to the Drafts folder through IMAP.

I spent about six hours building it and two hours testing it against 100 archived emails. Classification accuracy landed around 92% after prompt revisions. The biggest fix was cutting reply length: my first prompt asked the model to "be helpful," and the drafts were too long. I added "maximum 90 words, no greeting beyond Hi [name]" and the output became usable.

One honest limitation: the cheap model occasionally invents order numbers. I added a regex check against known order IDs, and any mismatch gets labeled `needs_review`. The agent is a fast filter and drafter, not an autonomous employee. Every reply still waits in Drafts for my approval.
