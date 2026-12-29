# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks I Actually Run (And the One Catch)

I automate roughly twelve hours of weekly busywork without paying a monthly tool bill. That is not a flex about being clever. It is a flex about being stubborn, because most of the “free automation” advice online quietly assumes you will eventually upgrade to a paid plan. These four playbooks do not. They run on free tiers, self-hosted open source, and one Google account. I have been running them long enough that I trust them more than I trust myself to remember.

## Playbook 1: The Lead Catcher (Google Form → Airtable → Email)

**What it does:** Every form submission becomes a row in Airtable and triggers a personalized reply email within sixty seconds.

**Stack:** Google Forms, Google Apps Script, Airtable free tier, Gmail.

**Setup, roughly forty-five minutes:**

1. Build the form with only the fields you actually need. Name, email, one qualifier question. Every extra field is a future maintenance burden.
2. In Airtable, create a table with columns matching the form fields plus a “Status” single-select (New / Replied / Dead).
3. Open the form’s responses sheet, then Extensions → Apps Script. Paste a function that reads the last row on form submit, POSTs it to the Airtable REST API with your base ID and personal access token, then sends a Gmail draft via `MailApp.sendEmail`.
4. Set the trigger to “On form submit.”

**The detail that matters:** I store the Airtable token in Script Properties, never in the code. Rotating it later takes thirty seconds.

## Playbook 2: The Invoice Nag (Google Sheets → Timed Emails)

**What it does:** Reads a sheet of invoices, and seven and fourteen days after the due date, sends a polite follow-up. At thirty days, it creates a task in my to-do app.

**Stack:** Google Sheets, Apps Script, Gmail, Todoist free tier (via email-to-task).

**The logic is boring on purpose:**

- Column A: client, B: amount, C: due date, D: paid (checkbox), E: last nudged.
- A daily time-driven trigger runs at 8 a.m. It loops rows where `paid == false` and `today > due date + 7`, checks `last nudged`, and only sends if the gap has passed.
- The email body is a template string with three variables. No AI generation. Predictable beats clever here.

**Numbers:** This saves me about ninety minutes a month and has recovered more than one invoice I had mentally written off.

## Playbook 3: The Content Recycler (RSS → Draft Queue)

**What it does:** Takes my published posts, pulls the RSS feed, and drops a summarized draft into a Notion database for repurposing into short posts.

**Stack:** n8n self-hosted, Notion API, RSS.

**Setup notes:**

- I run n8n on a cheap VPS I already pay for. If you do not have one, the free tier of any small host works for low volume; the workflow runs once a day and takes seconds.
- Workflow: Schedule trigger (daily 6 a.m.) → RSS Read → Function node that strips HTML and extracts the first 200 words → Notion “Create database page” with title, excerpt, and status “To repurpose.”
- I deliberately do not auto-publish. The draft queue is the product. Auto-publishing recycled content without a human read is how you ship typos at scale.

## Playbook 4: The Uptime Whisperer (GitHub Actions → Slack Webhook)

**What it does:** Pings three endpoints every fifteen minutes and posts to a Slack channel only when something is down or slow (over two seconds).

**Stack:** GitHub Actions (free minutes are generous for this), a tiny shell script, Slack incoming webhook.

```yaml
on:
  schedule:
    - cron: "*/15 * * * *"
jobs:
  ping:
    runs-on: ubuntu-latest
    steps:
      - run: |
          for url in https://a.example https://b.example https://c.example; do
            code=$(curl -o /dev/null -s -w "%{http_code}" --max-time 10 "$url")
            time=$(curl -o /dev/null -s -w "%{time_total}" --max-time 10 "$url")
            if [ "$code" != "200" ] || [ "$(echo "$time > 2" | bc)" -eq 1 ]; then
              curl -X POST -H 'Content-type: application/json' \
                --data "{\"text\":\"$url failed: HTTP $code in ${time}s\"}" \
                "$SLACK_WEBHOOK"
            fi
          done
```

Store the webhook in repository secrets. Done.

## The Honest Catch

Free automation is not free of maintenance. Every playbook above has a failure mode I have personally hit: Airtable renamed a column and broke Playbook 1; a Gmail sending limit paused Playbook 2 for a day; n8n updated and changed a node’s output shape; a Slack webhook expired and I did not notice for a week because, of course, the alerter was the thing that was broken.

The fix is not better tools. It is a weekly fifteen-minute review where I open each system, confirm the last run timestamp, and check for silent failures. I put it on my calendar like a dentist appointment. If you skip that review, free automation becomes free liability, and the paid plans start looking cheap.

If you build only one of these, build Playbook 2. It pays for itself the first month in recovered
