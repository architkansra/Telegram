# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I stopped paying for automation tools after a $29 monthly charge for a workflow that did one thing: move form submissions into a spreadsheet. I rebuilt the same process with free tools, and it has run without interruption for over a year. Zero-cost automation is not about finding loopholes or abusing trial accounts. It is about choosing tools that do not charge for the specific job you need done.

My stack runs on three layers. First, Google Apps Script for anything inside the Google ecosystem. Second, GitHub Actions for scheduled checks and webhooks. Third, a self-hosted n8n instance on a single cheap VPS for visual workflows that connect multiple services. Together they cost nothing beyond the $6 monthly VPS, which I would pay for hosting anyway.

Here is one concrete automation I use every week.

I receive invoices by email as PDF attachments. Instead of downloading them manually, I use a Google Apps Script that watches a specific Gmail label. When a new message arrives with that label, the script saves every PDF attachment to a Drive folder and logs the filename in a spreadsheet. The script is about 15 lines long. I set an installable trigger so it runs whenever new mail arrives. It processes roughly 40 files a month. The cost is zero. The setup took one afternoon.

The code looks like this:

```javascript
function saveInvoices() {
  var label = GmailApp.getUserLabelByName("Invoices");
  var threads = label.getThreads();
  var folder = DriveApp.getFolderById("YOUR_FOLDER_ID");
  var sheet = SpreadsheetApp.openById("YOUR_SHEET_ID").getSheets()[0];

  for (var i = 0; i < threads.length; i++) {
    var messages = threads[i].getMessages();
    for (var j = 0; j < messages.length; j++) {
      var attachments = messages[j].getAttachments();
      for (var k = 0; k < attachments.length; k++) {
        if (attachments[k].getContentType() === "application/pdf") {
          folder.createFile(attachments[k]);
          sheet.appendRow([messages[j].getDate(), attachments[k].getName()]);
        }
      }
    }
    label.removeFromThread(threads[i]);
  }
}
```

For tasks outside Google, I use GitHub Actions. I have a workflow that checks a public webpage every six hours and sends a message to a Discord webhook if the text changes. GitHub’s free tier gives 2,000 minutes of build time per month. My check uses about 15 minutes. The workflow file lives in a private repository, and the secret webhook URL is stored in repository settings so it is not exposed in the code.

For heavier visual automation, I run n8n with Docker. One container, 512 MB of RAM, two workflows. One watches an RSS feed and creates tasks in my todo list. Another takes form submissions from a static website and adds them to a spreadsheet. Because I host it myself, there are no per-task fees. The only limit is the VPS resources, which handle the load easily.

The honest trade-off is support. When a paid automation breaks, someone else fixes it. When my free script hits a quota, an API changes its authentication, or the VPS reboots, I am the support team. I spend roughly one hour a month patching broken pieces that a subscription service would handle silently. If you do not enjoy debugging cron logs or reading API changelogs, zero-cost automation will cost you time instead of money.

Start with one repetitive task that takes under five minutes. Automate it with a free tool you already have access to. Measure the time saved. If it works, add the next one
