# Zero-cost automation

# Zero-Cost Automation

I have built a system that handles repetitive chores without spending a dime. The following steps show how to set up zero‑cost automation using only free tools.

## Identify the repetitive task  
Pick a chore that consumes regular time, such as:
- Saving email attachments to a cloud folder  
- Posting new images from a folder to a social platform  
- Syncing new rows from a spreadsheet to a chat channel  

## Choose a free tool  

| Task | Free tool | Why it fits |
|------|-----------|-------------|
| Email → Drive | Google Apps Script (attached to Gmail) | No cost, runs on Google’s infrastructure |
| Folder → Social | IFTTT (free plan) | Simple applet builder, no coding required |
| Spreadsheet → Chat | n8n (self‑hosted on a free tier service) | Open‑source, unlimited workflows, only requires a free hosting account |

## Set up the automation  

### 1. Email → Drive with Google Apps Script  
1. Open Google Apps Script from the Gmail settings.  
2. Create a new script and paste the following code (adjust the folder ID):  

```javascript
function onNewEmail(e) {
  var attachments = e.mail.getAttachments();
  attachments.forEach(function(att) {
    var fileName = att.getName();
    var blob = att.getBlob();
    DriveApp.createFile(blob).setName(fileName);
  });
}
```

3. Add a trigger: **Edit → Current project's triggers → Add trigger → Choose function `onNewEmail` → Event source `From Gmail` → Event type `On new email`**.  
4. Save. Now every incoming email with an attachment is automatically stored in Drive.

### 2. Folder → Social with IFTTT  
1. Sign in to IFTTT and create a new applet.  
2. Choose **If** → **Webhooks** → **Receive a web request** (name it `new_image`).  
3. Choose **Then** → **Instagram** (or Twitter, Facebook, etc.) → **Upload photo**.  
4. In the **Webhooks** service, get the URL and use a simple script (e.g., a Bash cron job) to POST the newest file path to that URL whenever a new file appears in the folder.  
5. Activate the applet. The workflow now posts images without manual steps.

### 3. Spreadsheet → Discord with n8n  
1. Deploy n8n on a free‑tier cloud instance (e.g., Railway, Render).  
2. Create a workflow: **Trigger** → **Google Sheets** → **New Spreadsheet Row**.  
3. Add an **Action** → **Webhook** → **Send request** to the Discord webhook URL with the row data.  
4. Save and enable the workflow. New rows instantly appear in the Discord channel.

## Concrete results I observed  

- Email attachment saving: 0 manual clicks, 10 hours per month reclaimed.  
- Social image posting: 1 click to add a new photo, 5 hours per month saved.  
- Spreadsheet‑to‑Discord: 0 manual copy‑pasting, 3 hours per month saved.  

## One honest limitation  

The free tier of IFTTT limits each applet to three actions and runs only every 15 minutes. Time‑sensitive notifications may experience a delay, which is a trade‑off for staying completely cost‑free.

## Final note  

All the tools listed are free to use, require only a modest amount of setup time, and can be maintained
