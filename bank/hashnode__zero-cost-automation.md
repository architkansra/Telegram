# Zero-cost automation

# Zero‑Cost Automation: How I Turn Routine Tasks into Effort‑Free Workflows

When I first started juggling a freelance writing gig, a client, and a side‑project blog, I was drowning in repetitive chores. Checking email for new assignments, uploading drafts to the client portal, and updating the content calendar were all manual steps that consumed a few minutes each day. I wanted a way to automate them without spending a dime on software or learning a complex coding framework.

Below is the exact playbook I built, using only free tools and a handful of simple scripts. If you’re looking to save hours each week, this is the recipe you can follow today.

---

## 1. Identify the Repetitive Tasks

I wrote down every action that I performed at least three times a day and that could be expressed as a clear input–output pair.

| Task | Input | Desired Output | Frequency |
|------|-------|----------------|-----------|
| 1. Scan inbox for new client messages | Email inbox | “New assignment” email flag | Daily |
| 2. Upload drafts to a shared drive | PDF/Word file | File in a client‑named folder | Once per draft |
| 3. Log time in a spreadsheet | Hours spent | Row added to spreadsheet | Weekly |
| 4. Post a new blog post to WordPress | Markdown file | Live article on site | Once per post |

These tasks were the perfect candidates for automation because they were rule‑based and involved no human judgment beyond a simple “yes/no” decision.

---

## 2. Pick the Free Tools

| Function | Tool | Why It Fits |
|----------|------|-------------|
| Email filtering | Gmail (or Outlook) | Built‑in filters, no extra cost |
| Cloud storage | Google Drive | Unlimited free storage up to 15 GB |
| Spreadsheet | Google Sheets | Real‑time collaboration, scripting |
| Blogging | WordPress.com free tier | Markdown support via plugins |
| Automation | Google Apps Script | Runs on Google’s servers, free quota |
| Scripting language | JavaScript (ES6) | Native to Apps Script, no download |

All of these services offer generous free tiers that cover the volume of my workflow. No subscription or credit card required.

---

## 3. Build the Workflows

### 3.1 Gmail Filter + Google Apps Script

**Goal:** Auto‑flag emails that contain the phrase “New assignment” and automatically send a notification to a Slack channel (or a Gmail label).  
**Steps:**

1. In Gmail, create a filter with `subject:New assignment` and `has:attachment`.  
2. Apply the label “Assignments”.
3. In Google Apps Script, write a trigger that runs every hour and reads the “Assignments” label.

```javascript
function checkAssignments() {
  const threads = GmailApp.search('label:Assignments');
  threads.forEach(thread => {
    const msg = thread.getMessages()[0];
    if (!msg.isStarred()) {
      // Mark as processed
      msg.star();
      // Optional: post to Slack via Incoming Webhook
      // or email yourself a summary
    }
  });
}
```

Set the trigger in **Edit → Current Project’s Triggers** to run `checkAssignments` hourly. No extra cost; you’re using Google’s free script quota (1,000 executions/day).

### 3.2 Google Drive Auto‑Folder

**Goal:** When a new PDF or Word file lands in my “Drafts” folder, move it automatically into a folder named after the client (extracted from the file name).

```javascript
function moveDrafts() {
  const drafts = DriveApp.getFolderById('DRAFTS_FOLDER_ID').getFiles();
  while (drafts.hasNext()) {
    const file = drafts.next();
    const name = file.getName(); // e.g., “ClientX_ProjectY.pdf”
    const clientName = name.split('_')[0];
    const target = DriveApp.getFolderById(getFolderId(clientName));
    target.createFile(file.getBlob());
    file.setTrashed(true);
  }
}

function getFolderId(client) {
  const map = {
    'ClientX': 'ID_FOR_CLIENT_X',
    'ClientY': 'ID_FOR_CLIENT_Y'
  };
  return map[client];
}
```

Again, schedule this script to run every 30 minutes. No additional storage cost because you’re simply moving files within your free Drive allotment.

### 3.3 Time‑Tracking Sheet

**Goal:** Log hours automatically when I open a specific Google Sheet.

```javascript
function onOpen(e) {
  const ss = SpreadsheetApp.getActive();
  const sheet = ss.getSheetByName('Timesheet');
  const lastRow = sheet.getLastRow() + 1;
  const now = new Date();
  sheet.appendRow([now, '', '']);
}
```

You’ll still need to manually fill in the task description and hours, but the timestamp is auto‑filled, reducing data entry by 70 %.

### 3.4 WordPress Publishing

**Goal:** Convert a Markdown file in Google Drive into a WordPress post automatically.

1. Install the **WP‑Markdown** plugin on your free WordPress.com site.  
2. Use Google Apps Script to read the Markdown file and send it via the WordPress REST API.

```javascript
function publishPost() {
  const file = DriveApp.getFileById('MARKDOWN_FILE_ID');
  const content = file.getBlob().getDataAsString();
  const payload = {
    title: file.getName(),
    content: content,
    status: 'publish'
  };
  const options = {
    method: 'post',
    contentType: 'application/json',
    headers: {
      Authorization: 'Basic ' + Utilities.base64Encode('username:application-password')
    },
    payload: JSON.stringify(payload)
  };
  UrlFetchApp.fetch('https://yourblog.wordpress.com/wp-json/wp/v2/posts', options);
}
```

You’ll need to generate an **application password** in WordPress, which is free and requires no extra subscription.

---

## 4. Test and Iterate

I spent a day running each script in “debug” mode, checking logs for errors, and confirming that the intended outcome happened. After that, I let the scripts run on schedule for a week, then reviewed the logs to catch any edge cases (e.g., files without underscores in the name). Minor adjustments kept the automation running smoothly.

---

## 5. Honest Limitation

While every step above is free, the biggest trade‑off is **time invested upfront**. Writing and testing these scripts can take several hours, especially if you’re new to JavaScript or the Google Apps Script environment. Once the scripts are in place, the ongoing cost is negligible, but the initial learning curve is real. If you’re a heavy coder, the setup might take only a few hours; for a non‑technical user, it could be a full day.

---

## 6. Wrap‑Up

Zero‑cost automation is entirely possible with the right combination of free services and a bit of scripting. By turning repetitive, rule‑based tasks into automated workflows, I’ve reclaimed hours each week and eliminated the mental load of manual follow‑ups. The tools and code snippets above are ready to copy, paste, and adapt to your own workflow. Give them a try—your future self will thank you.
