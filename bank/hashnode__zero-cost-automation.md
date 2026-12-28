# Zero-cost automation

# Zero‑Cost Automation: Turning Everyday Tasks into Machines

I’ve spent years tinkering with spreadsheets, email filters, and scripts to shave hours off my workday. The most satisfying part? All of that friction disappears when you lift a task into automation—without spending a dime. In this guide I’ll walk you through a handful of free tools, concrete workflows, and a realistic look at what “free” really means. If you’re ready to make your routine chores run on autopilot, keep reading.

---

## 1. Why Zero‑Cost Automation Works

* **No subscription fees** – All the features I rely on are in the free tier of a popular platform or open‑source software.
* **Reusable building blocks** – Once you learn one automation, you can remix it for many other tasks.
* **Minimal maintenance** – Free tools tend to stay accessible because they’re battle‑tested in the wild.

My own productivity has jumped from juggling dozens of email threads to a single script that backs up files every night, while I get more time to code new products.

---

## 2. Core Free Tools to Use

| Tool | What It Does | Why It’s Free |
|------|--------------|--------------|
| **Google Apps Script** | Extends Google Workspace (Sheets, Docs, Gmail). Runs JavaScript in the cloud. | Built into G Suite with generous quotas. |
| **IFTTT** | “If this, then that” logic between apps (e.g., Twitter → Dropbox). | Free tier supports 3 applets per account. |
| **Zapier (Free Plan)** | Connects 2+ apps with 100 tasks/month. | Ideal for simple triggers, modest usage. |
| **GitHub Actions** | CI/CD and scheduled jobs; can run shell or Python scripts. | Free for public repos, 2 GB storage. |
| **Cron (Linux/macOS)** | Schedule shell commands. | Built into Unix‑like systems. |
| **Python + `schedule`** | Portable scheduling library. | Open source; runs on any OS. |

| Free Tool | Typical Use Case |
|---|---|
| Google Apps Script | Auto‑archive Gmail, sync Sheets to CSV, update Google Calendar. |
| IFTTT | Post a photo from Instagram to a Slack channel. |
| Zapier | Create a Trello card every time a new email arrives. |
| GitHub Actions | Run nightly backups of a database. |
| Cron | Rotate logs, clean temp folders. |
| Python `schedule` | Punch a simple “do‑something” every hour on any machine. |

---

## 3. A Sample Workflow: Auto‑Archiving Old Emails

### 3.1 Goal

Move all Gmail messages older than 30 days that have the label “Projects” into an archive folder, so the inbox stays clutter‑free.

### 3.2 Prerequisites

* A Gmail account.
* Basic familiarity with the Gmail web interface.

### 3.3 Steps

1. **Open Google Apps Script**  
   * Go to Google Drive → New → More → Google Apps Script.  
   * Name the project “Gmail Archiver”.

2. **Paste the Script**

   ```javascript
   function archiveOldProjectEmails() {
     const label = GmailApp.getUserLabelByName("Projects");
     const threads = label.getThreads();
     const cutoff = new Date();
     cutoff.setDate(cutoff.getDate() - 30); // 30 days ago

     var archived = 0;
     for (var i = 0; i < threads.length; i++) {
       var threadDate = threads[i].getLastMessageDate();
       if (threadDate < cutoff) {
         label.removeFromThread(threads[i]);
         GmailApp.moveThreadToArchive(threads[i]);
         archived++;
       }
     }
     Logger.log(archived + " threads archived");
   }
   ```

3. **Create a Trigger**  
   * Click the clock icon → “Add Trigger”.  
   * Choose `archiveOldProjectEmails` → “Time-driven” → “Day timer” → “Midnight to 1 AM”.  
   * Save.

4. **Authorize**  
   * The first run will ask for permission to access Gmail.  
   * Grant access.

5. **Test It**  
   * Manually run `archiveOldProjectEmails` from the script editor.  
   * Check the “Archived” label in Gmail.

Now, every night a script silently cleans your inbox.

### 3.4 How It Scales

* Add more labels or rules by adjusting the `label` variable.  
* Increase the age threshold by changing the `30` in `setDate`.  
* If your inbox swells, retain the `Logger.log` output for audit purposes (view in Execution Log).

---

## 4. Example: Syncing a Local Folder to Google Drive

### 4.1 Goal

Every time a new file lands in `~/Documents/ToUpload`, copy it to a Drive folder “Uploads” and delete the local copy.

### 4.2 Prerequisites

* `gdrive` command‑line tool (free, open source) or `rclone` (more powerful).  
* A Bash shell (macOS, Linux, or Windows Subsystem for Linux).

### 4.3 Steps

1. **Install `rclone`**  
   * Follow the quick‑start guide on the rclone site.  
   * Configure a remote for Google Drive (`rclone config` → `drive` type, OAuth flow).

2. **Create a Bash Script**

   ```bash
   #!/usr/bin/env bash
   SRC=~/Documents/ToUpload
   DEST=remote:Uploads
   for file in "$SRC"/*; do
     if [ -f "$file" ]; then
       rclone copy
