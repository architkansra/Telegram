# Zero-cost automation

# Building Zero-Cost Automation That Actually Runs

I stopped paying for automation when I realized my monthly subscription bill cost more than the time the workflows saved. That was the moment I started rebuilding everything using only free tiers, self-hosted software, and scripts that run on infrastructure I already owned.

Here is the stack I use, the exact workflows I run, and the trade-off I accept to keep it free.

## The zero-cost stack

I rely on four tools that do not require a credit card to start.

**GitHub Actions** handles scheduled checks and lightweight compute. A free account includes a monthly allowance of build minutes that is more than enough for daily or hourly jobs. I use it to run a Python script that checks a public webpage for changes and sends me an email when the HTML differs from the last run.

**n8n self-hosted** is my workflow engine. I run it inside a Docker container on an old laptop that stays plugged in at home. The community edition is free, and I connect it to services through their APIs without paying for a cloud-hosted automation platform.

**Google Apps Script** acts as the glue inside Google Workspace. It is free with a standard Google account and can read Gmail, write to Google Drive, and call webhooks without leaving Google’s infrastructure.

**Make** covers the remaining integrations. The free tier allows 1,000 operations per month, which is sufficient for low-volume personal workflows like logging form submissions to a spreadsheet.

## A concrete workflow: email attachments to cloud storage

I built this automation because I was manually downloading receipts and invoices from a shared inbox.

1. Open Gmail and create a label named `Receipts`.
2. Open Google Apps Script and create a new project.
3. Paste this function:

```javascript
function saveReceipts() {
  var label = GmailApp.getUserLabelByName('Receipts');
  var threads = label.getThreads();
  
  for (var i = 0; i < threads.length; i++) {
    var messages = threads[i].getMessages();
    for (var j = 0; j < messages.length; j++) {
      var attachments = messages[j].getAttachments();
      for (var k = 0; k < attachments.length; k++) {
        var file = attachments[k];
        DriveApp.createFile(file).setName(messages[j].getSubject() + '_' + file.getName());
      }
    }
    threads[i].removeLabel(label);
  }
}
```

4. In the Apps Script editor, click the clock icon to add a trigger.
5. Choose `saveReceipts`, set it to run every hour, and save.

The script moves every attachment from the labeled thread into Drive, then removes the label so it does not process the same email twice. I check the Drive folder once a week instead of digging through email.

## A second workflow: uptime checks without a monitoring service

I run a GitHub Action on a cron schedule that hits an endpoint I care about and exits with an error if the response is not `200 OK`.

```yaml
name: Uptime Check
on:
  schedule:
    - cron: '0 */6 * * *'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Ping endpoint
        run: |
          STATUS=$(curl -o /dev/null -s -w "%{http_code}" https://example.com/health)
          if [ "$STATUS" != "200" ]; then
            echo "Endpoint returned $STATUS"
            exit 1
          fi
```

If the check fails, GitHub marks the run as failed. I configured the repository to send me an email on workflow failure, so I get an alert without paying for a dedicated uptime monitor.

## The honest limitation

Free
