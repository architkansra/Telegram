# Zero-cost automation

# Zero‑Cost Automation

I have built a completely free workflow that handles three recurring tasks for me: gathering new blog post titles from an RSS feed, appending them to a Google Sheet, and sending a daily digest email. Below is the step‑by‑step setup I use, along with the concrete tools and numbers that keep the whole system running without any monetary cost.

## 1. Pull RSS data with Google Apps Script  
I create a new Google Sheet and open **Extensions → Apps Script**. The script below runs on a 15‑minute trigger and writes each new title to a separate row.

```javascript
function fetchPosts() {
  const feedUrl = 'https://example.com/rss.xml';
  const response = UrlFetchApp.fetch(feedUrl);
  const xml = XMLService.parse(response.getContentText());
  const items = xml.getRootElement().getElementsByName('item');
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();

  items.forEach(item => {
    const title = item.getElementsByName('title')[0].getText();
    const link  = item.getElementsByName('link')[0].getText();
    sheet.appendRow([new Date(), title, link]);
  });
}
```

The trigger is set to **Time‑driven → Minutes timer → Every 15 minutes**. This schedule processes roughly 200 items per hour, well within the free quota of UrlFetchApp (30 000 calls per day).

## 2. Notify via IFTTT webhook  
When a new row is added, I want a quick push notification on my phone. I use IFTTT’s free webhook service:

1. Create an applet: **If** “Webhooks – Receive a web request” (event name: `new_post`).  
2. **Then** “Notifications – Send a notification” with the title and link.

In the Apps Script, after `appendRow`, I add:

```javascript
UrlFetchApp.fetch('https://maker.ifttt.com/trigger/new_post/with/key/YOUR_IFTTT_KEY',
  {method: 'post', payload: {value1: title, value2: link}});
```

The free tier of IFTTT allows up to 3 applets and 10 000 events per month, which is ample for this use case.

## 3. Daily digest email with n8n  
To avoid manual checks, I run a nightly job that reads the sheet and emails a summary. I self‑host **n8n** on a free‑tier Fly.io instance (the free tier provides 256 MiB RAM and 1 GB storage, sufficient for the lightweight workflow).

The n8n workflow consists of:

1. **Google Sheets** node – read the last 20 rows (the newest posts).  
2. **Function** node – format a markdown list.  
3. **SMTP** node – send the email via Gmail’s free SMTP (no extra cost).  

The workflow is triggered by a **Cron** node set to `0 8 * * *` (8 am UTC). Since Fly.io’s free tier allows up to 3 hours of runtime per month, the job stays well within limits.

## 4. Backup with GitHub Actions  
I also keep a local copy of the Google Sheet export. A GitHub Actions workflow runs on the free tier (2 000 minutes per month) and executes a Python script that:

* Downloads the sheet as CSV using the Google Sheets API (service account with read‑only permission).  
* Commits the file to a private repository and pushes to GitHub.

The YAML snippet:

```yaml
name: Backup Sheet
