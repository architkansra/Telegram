# Zero-cost automation

# Zero-Cost Automation: The Stack I Run Without Paying a Monthly Fee

I stopped paying for automation when my monthly bill hit $47 for a workflow that ran twice a day. At that price, the time saved wasn't worth the subscription. I rebuilt the same logic using tools with permanent free tiers or open-source software I host myself, and I haven't paid for automation since.

Here is exactly what I use, how I put it together, and where it falls short.

## The tools I actually rely on

I keep the stack small. More tools means more breakage, and breakage costs time.

- **Google Apps Script**: Free with any Google account. Runs JavaScript in the cloud with time-driven triggers. I use it for Gmail, Sheets, and Drive workflows.
- **GitHub Actions**: Free for public repositories and 2,000 minutes per month for private ones. Good for scheduled scripts, API polling, and file processing.
- **n8n (self-hosted)**: Open-source workflow automation. I run it in Docker on hardware I already own, so the only cost is electricity.
- **Telegram Bot API**: Free to send messages to myself or a private channel for alerts.

I do not use Zapier or Make for anything critical anymore. Their free tiers run out quickly, and I do not want my automation to stop because I hit an operation limit.

## A concrete example: archiving Gmail attachments to Drive

This is the first automation I moved off a paid service. It watches a Gmail label for new messages with attachments and saves those files to a specific Google Drive folder.

1. Open Google Sheets, then go to **Extensions > Apps Script**.
2. Delete the default code and paste this:

```javascript
function archiveAttachments() {
  var label = GmailApp.getUserLabelByName("Invoices");
  var threads = label.getThreads();
  var driveFolder = DriveApp.getFolderById("YOUR_FOLDER_ID_HERE");

  for (var i = 0; i < threads.length; i++) {
    var messages = threads[i].getMessages();
    for (var j = 0; j < messages.length; j++) {
      var attachments = messages[j].getAttachments();
      for (var k = 0; k < attachments.length; k++) {
        driveFolder.createFile(attachments[k]);
      }
    }
    label.removeFromThread(threads[i]);
  }
}
```

3. Replace `YOUR_FOLDER_ID_HERE` with the ID from your Drive folder URL.
4. In the Apps Script editor, click the clock icon to add a trigger. Choose **archiveAttachments**, **Time-driven**, **Hour timer**, and **Every 6 hours**.
5. Authorize the script when prompted. It needs permission to read Gmail and write to Drive.

This processes roughly 40 to 60 emails per week for me. It costs nothing and runs without me touching it.

## A second example: checking a webpage with GitHub Actions

When I need to monitor a page that does not offer an RSS feed, I use a small Python script inside GitHub Actions.

Create `.github/workers/check.yml`:

```yaml
name: Check Page
on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run check
        run: |
          python3 -c "
import requests
url = 'https://example.com/page'
r = requests.get(url, timeout=10)
if 'out of stock' in r.text.lower():
    print('Still unavailable')
else:
    print('Changed!')
    "
```

This runs every six hours on GitHub’s infrastructure. If I want
