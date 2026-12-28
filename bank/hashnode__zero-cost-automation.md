# Zero-cost automation

# Zero-Cost Automation: A Practitioner's Guide to Workflows That Don’t Ask for a Credit Card

When I first needed to connect a public form to a notification system, every tutorial I found assumed I’d happily slide a credit card into a payment form. I wasn’t ready to pay for middleware just to move a few rows of data from point A to point B. What followed was a period of trial, error, and eventually, a setup that has run reliably for years without a single subscription fee. If you’re in a similar spot—looking to automate repetitive tasks without opening your wallet—here’s exactly how I built it, the tools I relied on, and the one trade-off I’ve learned to live with.

### The Stack I Chose (and Why It’s Still Free)

All of the tools below have free tiers that aren’t time-limited “trials.” They’re functional forever, provided you work within their design boundaries.

1. **Google Forms + Google Sheets** – Capturing input is free, and the spreadsheet acts as both database and trigger source.
2. **Google Apps Script** – A JavaScript-based environment that runs on Google’s infrastructure. Scripts can be set to run on a timer or on form submission, and the free quota is generous enough for personal-to-small-business workloads.
3. **n8n.io (self-hosted)** – For workflows that need multiple steps, decision nodes, or API calls that Google’s native tools can’t handle. I run n8n on a cheap $4/month VPS, but the software itself is free, open-source, and can be installed on local hardware if you prefer air-gapped setups.
4. **GitHub Actions** – If your automation involves code repos, deploying scripts, or interacting with developer APIs, the free tier includes 2,000 minutes of CI/CD time per month, which covers a surprising amount of scheduled tasks.

### A Concrete, Step-by-Step Example

Let’s say you want to receive an email every time someone submits a contact form on a static site, without paying for a service like Mailchimp or Zapier. Here’s how I architected it:

1. **Create a Google Form** with the fields you need (name, email, message). Set it to collect responses in a new Google Sheet.
2. **Open the linked Sheet**, go to `Extensions > Apps Script`, and delete the default `myFunction` stub. I wrote a script that runs on form submit, formats the response into a readable paragraph, and sends it via Gmail:

```javascript
function onFormSubmit(e) {
  const sheet = e.range.getSheet();
  const lastRow = sheet.getLastRow();
  const data = sheet.getRange(lastRow, 1, 1, sheet.getLastColumn()).getValues()[0];
  const name = data[0] || 'Anonymous';
  const msg = data[1] || '';
  MailApp.sendEmail({
    to: 'your-email@example.com',
    subject: `New contact form submission from ${name}`,
    body: `You’ve received a new message:\n\n${msg}\n\nSubmitted by: ${name}`
  });
}
```

3. **No further configuration is needed.** The script attaches to the form’s trigger menu (`Triggers > Add Trigger > onFormSubmit > Run > onFormSubmit > Save`). Every submission triggers the script instantly, and the email lands in your inbox at zero cost.

For more complex branching—like “if the message contains ‘urgent,’ tag it differently”—I migrated the logic into an n8n workflow. A simple n8n flow I built routes form-submitted data into a Trello card, posts to a Slack channel, and logs the entry to a GitHub issue. The entire flow runs on the same V
