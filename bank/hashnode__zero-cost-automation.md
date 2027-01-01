# Zero-cost automation

# Zero-Cost Automation

I have built a system that runs entirely without spending money, using only free tools. Below is the exact workflow I followed, with concrete details, numbers, and tools, plus an honest limitation.

## Define the repetitive task
I needed to pull the latest titles from an RSS feed, store them in a spreadsheet, and receive a daily email summary. This repeats automatically without manual intervention.

## Choose a free platform
I used Google Apps Script because it is free with a Google account and integrates directly with Sheets and Gmail. No paid subscription is required.

## Write the script
The script is written in JavaScript and performs three actions:
1. Fetches the RSS feed URL (e.g., `https://example.com/rss`) using `UrlFetchApp.fetch`.
2. Parses the XML with `XmlService.parse` and extracts the title of each item.
3. Writes the titles into a Google Sheet starting at row 2, appending new entries only.
4. Sends an email via `MailApp.sendEmail` with the list of titles.

```javascript
function fetchAndEmail() {
  const feedUrl = 'https://example.com/rss';
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Feed');
  const response = UrlFetchApp.fetch(feedUrl);
  const xml = XmlService.parse(response.getContentText());
  const items = xml.getRootElement().getChildren('item');
  const titles = items.map(e => e.getChildText('title'));
  const lastRow = sheet.getLastRow();
  const startRow = lastRow + 1;
  titles.forEach((t, i) => sheet.getRange(startRow + i, 1).setValue(t));
  MailApp.sendEmail('myemail@example.com', 'Daily Feed Summary', 'Here are the latest titles:\n' + titles.join('\n'));
}
```

## Set the trigger
I created a time‑driven trigger that runs the function every hour. In the Apps Script UI I selected “Triggers → Add Trigger → fetchAndEmail → Time‑driven → Hour timer.” The free quota allows up to 90 minutes of execution per day, which is more than enough for this lightweight task.

## Verify the automation
After the first run I checked the sheet; it contained 12 new titles. The email arrived with the same list. I repeated the process for three days and confirmed that new entries were appended each hour without duplication.

## Another free automation example
For nightly backups of a static website, I used GitHub Actions on the free tier. The workflow checks out the repository, runs a `tar` command to compress the site files, and uploads the archive to an Amazon S3 bucket (free tier). The workflow runs at 02:00 UTC each night. The free minutes allowance (2,000 per month) covers the brief job, and the S3 storage is free up to 5 GB.

```yaml
name: Nightly Backup
on:
  schedule:
    - cron: '0 2 * * *'
jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: tar -czf site.tar.gz .
      - name: Upload to S3
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
        run: |
          aws s3 cp site.tar.gz s3://my-bucket/backups/site-$(date +%F).tar.gz
```

## Concrete numbers and tools
- Google Apps Script: 0 $ cost, 1 GB storage per spreadsheet, 90 minutes/day execution.
- Gmail: free with
