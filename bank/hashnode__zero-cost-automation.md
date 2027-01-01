# Zero-cost automation

# Running My Automation on a Zero-Dollar Budget

I used to spend Friday afternoons copying rows from one spreadsheet into another, then emailing the result to three people. It took forty minutes every time, and I kept forgetting a column. I decided to stop doing it by hand, but I also refused to pay for a subscription just to move data around.

Here is the setup I built, what it costs, and where it breaks down.

## The stack I actually use

Everything in this pipeline runs on free tiers or local hardware. I do not enter a credit card for any of it.

- **GitHub Actions** – triggers workflows on a schedule or when code is pushed. My account includes a monthly allotment of build minutes at no charge.
- **Python 3** – handles the logic inside those workflows. I install only standard-library modules plus `requests` so I do not depend on heavy packages.
- **Google Apps Script** – reads and writes to Google Sheets without spinning up a server.
- **n8n** – self-hosted through Docker on an old laptop I keep plugged in at home. It connects services that do not have native webhooks.
- **A free webhook service** – catches notifications and forwards them to a Discord channel I created for logs.

Total monthly cost: zero dollars.

## A concrete example: the weekly report pipeline

I automate a report that pulls numbers from a form, formats them, and sends a summary to a team channel.

**Step 1: Collect the data**

A Google Form writes responses to a Google Sheet. I open Apps Script from the sheet (Extensions > Apps Script) and paste a function that grabs the last row:

```javascript
function sendNewResponse() {
  var sheet = SpreadsheetApp.getActiveSheet();
  var lastRow = sheet.getLastRow();
  var data = sheet.getRange(lastRow, 1, 1, 5).getValues()[0];
  
  var payload = JSON.stringify({
    name: data[0],
    email: data[1],
    score: data[2],
    timestamp: data[4]
  });
  
  UrlFetchApp.fetch("YOUR_N8N_WEBHOOK_URL", {
    method: "post",
    contentType: "application/json",
    payload: payload
  });
}
```

I set a trigger so this runs on every form submission. That costs nothing.

**Step 2: Process it in n8n**

On the old laptop, I run n8n in Docker:

```bash
docker run -it --rm \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  n8nio/n8n
```

I create a workflow with these nodes:

1. **Webhook** – receives the JSON from Apps Script.
2. **Code** – a short JavaScript block that validates the score. If it is below 70, the workflow flags the row for review.
3. **HTTP Request** – appends a row to a second Google Sheet using the Sheets API with a service account key I generated once.
4. **Discord** – posts a one-line message to a private channel: `New response: [name] scored [score]`.

The whole workflow takes about two seconds to execute.

**Step 3: Schedule cleanup**

Every Sunday at 02:00, a GitHub Actions workflow runs a Python script that archives rows older than thirty days into a separate tab and sends me an email if the archive contains more than one hundred rows.

The workflow file looks like this:

```yaml
name: Weekly Archive
on:
  schedule:
    - cron: '0 2 * * 0'
jobs:
  archive:
    runs-on: ubuntu-latest
    steps:
      - uses:
