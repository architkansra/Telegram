# Zero-cost automation

# Zero‑Cost Automation: Turning Repetitive Tasks into Effortless Workflows

I’ve spent the last decade juggling spreadsheets, sending countless emails, and hunting for the same data across dozens of cloud services. When I finally found a way to automate the most time‑consuming parts of my workflow *without spending a dime*, my productivity jumped from a few hours a week to almost nothing. Below is the exact playbook I use—every tool, command, and step—so you can replicate the same results. If you’re ready to reclaim your time, read on.

---

## 1. Identify the “Low‑Hanging Fruit”

### 1.1 Map the Repetition
- **List every task that takes > 5 minutes** in a single day.
- Note the **inputs, outputs, and tools** involved.
- Prioritize tasks that happen *daily* or *weekly*.

*Example:* Every morning I pull a CSV from a shared Google Sheet, filter rows, and email a summary to my manager. That’s ~10 minutes a day.

### 1.2 Define the Success Criteria
- **Accuracy**: Must match manual output 100 % of the time.
- **Speed**: Should complete in < 30 seconds.
- **Maintainability**: Easy to update if the source format changes.

---

## 2. Build a Zero‑Cost Automation Stack

| Tool | Why it’s free | Primary Use |
|------|---------------|-------------|
| **Google Apps Script** | Built into Google Workspace, free tier unlimited for personal accounts | Automate Google Sheets, Gmail, Drive |
| **Zapier (Free Tier)** | 5 “Zaps” per month, 100 tasks/month | Connect non‑Google services |
| **IFTTT** | 5 applets, unlimited triggers | Simple “if‑this‑then‑that” rules |
| **Python (local)** | Open source, runs on any OS | Custom scripts for complex logic |
| **GitHub Gist** | Unlimited public snippets | Store and version your scripts |

> *Honest limitation:* Free tiers have task limits (e.g., 100 Zapier tasks/month). If your workflow expands beyond that, you’ll need a paid plan or split the automation across multiple tools.

---

## 3. Step‑by‑Step Example: Automating the Morning CSV Summary

### 3.1 Pull CSV from Google Sheet

1. **Create a Google Sheet** named `DailyData`.
2. In **Apps Script** (Tools → Script editor), paste:

   ```javascript
   function getCSV() {
     var ss = SpreadsheetApp.openByName('DailyData');
     var sheet = ss.getSheetByName('Raw');
     var data = sheet.getDataRange().getValues();
     var csv = data.map(row => row.join(',')).join('\n');
     return csv;
   }
   ```

3. Save and **Run** the function once to grant permissions.

### 3.2 Filter Rows Locally with Python

1. Create a Python file `filter.py`:

   ```python
   import csv, sys

   def filter_rows(csv_text, threshold=50):
       reader = csv.DictReader(csv_text.splitlines())
       filtered = [row for row in reader if int(row['Score']) > threshold]
       return filtered

   if __name__ == "__main__":
       csv_text = sys.stdin.read()
       result = filter_rows(csv_text)
       for row in result:
           print(row)
   ```

2. Run locally (or in a free cloud shell) to test:

   ```bash
   echo "$(getCSV)" | python filter.py
   ```

### 3.3 Email the Summary

1. Back in **Apps Script**, add:

   ```javascript
   function sendSummary() {
     var csv = getCSV();
     var filtered = runPython(csv); // call external script via Apps Script's UrlFetchApp if hosted
     GmailApp.sendEmail(
       'manager@example.com',
       'Daily Score Summary',
       'Please find the filtered results attached.',
       {attachments: [Utilities.newBlob(filtered.join('\n'), 'text/csv', 'summary.csv')]}
     );
   }
   ```

> *Tip:* If you prefer not to host the Python script, use Zapier to run a code step or use Google Sheets’ built‑in `FILTER` function to handle logic entirely within Sheets.

### 3.4 Schedule the Automation

- In **Apps Script**, click **Triggers** → **Add Trigger** → `sendSummary` → **Time-driven** → **Every day** → **Mid‑night**.

Now, every day, the script pulls the CSV, filters it, and emails a clean summary—no manual effort required.

---

## 4. Automating Cross‑Platform Workflows with Zapier

When your data lives outside Google Workspace, Zapier’s free tier still covers many common tasks.

1. **Trigger**: New row added to a Google Sheet.
2. **Action 1**: Filter the row (Zapier’s built‑in filter).
3. **Action 2**: Post a message to a Slack channel.
4. **Action 3**: Create a Trello card with the row data.

*Implementation:* Create a new Zap, set up each step, and test. You’ll get up to 100 tasks per month—enough for most small‑team workflows.

---

## 5. Maintaining Your Automations

| Task | Frequency |
|------|-----------|
| Test triggers after a change in data format | Monthly |
| Update filter thresholds | As needed |
| Check task limits (Zapier, IFTTT) | Every 15 days |
| Archive unused Zaps or Scripts | Quarterly |

Keeping a simple **README.md** in a GitHub Gist helps track what each automation does and who can edit it.

---

## 6. One Honest Trade‑Off

While zero‑cost tools cover a vast majority of routine tasks, they **lack advanced error handling**. If a downstream service (e.g., a SaaS API) returns an unexpected response, the free tier won’t notify you automatically. You’ll need to:

- Add **try‑catch** blocks in your code.
- Manually monitor logs or set up a basic email alert.

For critical processes, consider a paid plan or a lightweight monitoring tool (e.g., UptimeRobot) that can watch the script’s output URL.

---

## 7. Takeaway

By combining Google Apps Script, Zapier, and lightweight Python scripts, you can automate the majority of repetitive work without spending a single dollar. The key is:

1. **Start small**—pick a task that repeats daily.
2. **Layer tools**—use the most cost‑effective option for each step.
3. **Document**—keep a versioned record so you or a teammate can tweak the workflow later.

Give it a try on one of your daily chores. The time saved will make the initial setup feel like a small investment in your own efficiency. Happy automating!
