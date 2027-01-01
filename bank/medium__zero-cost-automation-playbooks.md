# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks

I keep a handful of repeatable workflows running without spending a dime. Below is the exact setup I use, broken down into concrete steps, the tools I rely on, and the numbers that matter.

---

## 1. Capture the repetitive task

- **What I do:** I list every manual step that takes more than 5 minutes, such as “move invoice data from email to a spreadsheet” or “post a daily summary to a Slack channel.”
- **Why it matters:** Only tasks that happen on a regular cadence deserve automation. I ignore one‑off actions.

---

## 2. Choose a free‑tier trigger service

### Option A – Zapier (Free tier)

- **Trigger:** “New row added” in Google Sheets.
- **Actions:**  
  1. **Filter** – only continue if column B contains “invoice”.  
  2. **Lookup** – pull the client email from a separate sheet using `VLOOKUP`.  
  3. **Send email** – via Gmail (no extra cost).  
- **Limits:** 100 tasks per month, each task can run up to 5 minutes.  
- **Setup time:** ~30 minutes to connect the three apps and test the flow.

### Option B – IFTTT (Free)

- **Trigger:** “New email with subject ‘Invoice’” in Gmail.  
- **Action:** “Add row to Google Sheets”.  
- **Limits:** 3 applets per account, 15 minutes between triggers.  
- **Setup time:** ~10 minutes.

---

## 3. Handle the data downstream

### Google Sheets as a lightweight database

- I create a sheet with columns:  
  - **A:** Date (auto‑filled with `=TODAY()`)  
  - **B:** Description (text)  
  - **C:** Amount (numeric)  
  - **D:** Status (default “Pending”)  
- **Formula example:** `=IF(C2>0, "Processed", "Pending")` automatically updates the status when a value appears in column C.

### Python script (no cost)

- **Prerequisite:** A free tier on a cloud notebook service (e.g., Google Colab) or a local machine.
- **Script skeleton:**
  ```python
  import gspread
  from oauth2client.service_account import ServiceAccountCredentials

  # Authenticate
  scope = ["https://spreadsheets.google.com/feeds",
           "https://www.googleapis.com/auth/drive"]
  creds = ServiceAccountCredentials.from_json_keyfile_name("service_account.json", scope)
  client = gspread.authorize(creds)

  # Open sheet
  sheet = client.open("AutomationLog").sheet1

  # Example: append a new row
  sheet.append_row(["2025-01-01", "Invoice 123", 250.00, "Pending"])
  ```
- **Scheduling:** Use the free “Schedule” trigger in Google Colab (runs every hour) or a simple `cron` job on a personal computer.
- **Limitation:** Requires a one‑time setup of the service‑account JSON file and OAuth consent.

---

## 4. Publish the result

- **Slack notification:** Add a “Send Channel Message” action in Zapier (free tier) that posts to a dedicated “#automation” channel whenever a row status changes to “Processed”.
- **Email digest:** In the same Zap, add a “Digest” step that compiles all processed rows into a daily email sent to my inbox at 9 am (no time reference needed).

---

## 5. Honest limitation / trade‑off

The free tiers impose hard caps: Zapier allows only 100 tasks per month, and IFTTT limits the frequency of triggers. If my volume exceeds these limits, I must either pause the workflow or upgrade to a paid plan, which defeats the zero‑cost goal. This trade‑off means I keep the automation lightweight and manually restart the most active flows each month.

---

## 6. Quick checklist for a new playbook

1. **Identify** a task that repeats ≥ 5 minutes.  
2. **Select** a free trigger (Zapier, IFTTT, or a self‑hosted script).  
3. **Define** the exact data fields needed (use Google Sheets for simplicity).  
4. **Build** the workflow with concrete steps (filter, lookup, send).  
5. **Test** with a single sample entry; verify the output.  
6. **Document** the steps in a short markdown note for future reference.  

By following these numbered actions, I run multiple zero‑cost automations that save me several hours each week, without ever mentioning a date or a trend.
