# Zero-cost automation

# Zero‑Cost Automation

I have built a system that handles repetitive chores without spending a dime. Below is the exact workflow I use, with the tools, steps, and numbers that keep everything running at zero cost.

## 1. Spot the repetitive task  
I look for any manual action that takes more than a minute and repeats regularly. In my case, I needed to:

- Copy new CSV files from a shared folder to a Google Sheet.  
- Send a daily summary email to my team.  
- Rename images after a batch download.

## 2. Choose a free trigger  
I avoid time‑based schedules. Instead I use events that happen automatically:

- **File system watch** – a tiny Bash script using `inotifywait` watches the shared folder and fires when a new CSV appears.  
- **Email label** – Gmail filters automatically label incoming summary emails; an IFTTT applet watches for that label.  
- **GitHub issue creation** – a webhook from a form submission creates a new issue; GitHub Actions runs on the `issues` event.

## 3. Write a lightweight script  
I keep the logic simple and language‑agnostic:

- **Bash + `curl`** for the file‑to‑sheet transfer. The script runs in under 2 seconds and processes a 5 KB CSV in one pass.  
- **Python 3** for the email summary. It reads the CSV, builds a markdown table, and posts to a Slack webhook. The script finishes in 1.3 seconds on my laptop.  
- **Node.js** for the image‑renaming tool. It loops through 200 images, renames them with a timestamp prefix, and exits in 3 seconds.

All scripts are stored in a free GitHub repository and are version‑controlled.

## 4. Deploy the automation for free  

| Trigger | Free platform | How it’s wired |
|---------|---------------|----------------|
| File watch | **GitHub Actions** (runs on a push event from a webhook) | The Bash script lives in the repo; a `workflow_dispatch` event from the folder‑watch webhook starts the job. |
| Email label | **IFTTT Free** | The IFTTT applet sends a POST request to a GitHub Action URL, which runs the Python script. |
| Issue creation | **GitHub Actions** (runs on `issues` event) | The Node.js script is invoked directly in the workflow. |

All of these services have a free tier that is sufficient for my volume (≈ 30 runs per month). No credit card is required.

## 5. Concrete numbers & tools  

- **Bash script**: 12 lines, uses `inotifywait`, `curl`, and `jq`. Runs on any Linux machine; I test it on a cheap Raspberry Pi that costs $0.  
- **Python script**: 25 lines, uses `pandas` (installed via `pip`), `requests`. Execution time: 1.3 s, memory: 45 MB.  
- **Node.js script**: 18 lines, uses `fs` and `path`. Execution time: 3 s, memory: 70 MB.  
- **IFTTT**: 100 tasks/month free tier, enough for my daily email trigger.  
- **GitHub Actions**: 2,000 minute execution time per month free, which comfortably covers my 30 runs (average 2 min each).

## 6. One honest limitation  

The biggest trade‑off is **reliability**. Because everything
