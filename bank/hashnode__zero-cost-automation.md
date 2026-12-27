# Zero-cost automation

# Zero‑Cost Automation: How to Automate Workflows Without Spending a Dime

Automation is often equated with pricey software suites, custom code, or large‑scale infrastructure. In reality, the most powerful automations are built from free or open‑source tools that fit neatly into the tools you already use. Below is a step‑by‑step guide that turns everyday repetitive tasks into frictionless processes without touching your budget.

---

## 1. Identify the “Repetitive Routines” You Want to Automate

Start with a concrete list. Example tasks:

| # | Task | Frequency | Pain Point |
|---|------|-----------|------------|
| 1 | Weekly status‑report emails | 7× a week | Typing the same template, copying data |
| 2 | Image resizing for social media | 3× a day | Manual editing in Photoshop |
| 3 | Tagging GitHub issues by priority | 20× a day | Manual categorisation |
| 4 | Data export from a spreadsheet to a CSV | 1× a week | Copy‑paste, formatting errors |

Pick the top two or three that consume the most time or are most error‑prone. Those are your automation targets.

---

## 2. Choose the Right Free Tools

| Task | Recommended Free Tool | Why It Works |
|------|-----------------------|--------------|
| Email templates | Gmail + Boomerang for Gmail (free tier) | Auto‑insert templates, schedule sends |
| Image resizing | **ImageMagick** (CLI) or **GIMP** (GUI) | Batch processing via scripts |
| GitHub issue tagging | **GitHub Actions** (free for public repos) | Trigger on issue creation, add labels |
| CSV export | **Google Apps Script** (free) | Automate spreadsheet to CSV export |

All of these tools are available on Windows, macOS, and Linux. If you’re already using one of them, you’re already halfway there.

---

## 3. Build the Automation Workflow

### 3.1 Email Template Automation with Boomerang

1. **Create a Gmail Draft**  
   - Include placeholders like `{{Name}}`, `{{Date}}`.
2. **Install Boomerang for Gmail** (free tier).  
3. **Set up a Template**  
   - In Boomerang, click *Template* → *Create a Template* → paste draft → save.
4. **Schedule**  
   - Use *Schedule* to send the email at a set time each week.  
5. **Optional: Merge Data**  
   - If you have a CSV of recipients, use Boomerang’s *Mail Merge* add‑on (free for 50 recipients).

**Result**: A single click (or scheduled send) replaces 5–10 minutes of manual typing.

### 3.2 Batch Image Resizing with ImageMagick

1. **Install ImageMagick** (`sudo apt-get install imagemagick` on Linux, Homebrew on macOS).  
2. **Create a Shell Script** (`resize_images.sh`):

   ```bash
   #!/bin/bash
   INPUT_DIR="raw_images"
   OUTPUT_DIR="resized"
   SIZE="1080x1080"
   
   mkdir -p "$OUTPUT_DIR"
   
   for img in "$INPUT_DIR"/*.{jpg,png}; do
     filename=$(basename "$img")
     convert "$img" -resize "$SIZE" "$OUTPUT_DIR/$filename"
   done
   echo "Resizing complete."
   ```

3. **Run**: `bash resize_images.sh`.  
4. **Schedule** (optional) with `cron` or Windows Task Scheduler for daily runs.

**Result**: One script turns dozens of images into social‑ready formats in seconds.

### 3.3 Auto‑Labeling GitHub Issues

1. **Create a GitHub Action** (`.github/workflows/auto-label.yml`):

   ```yaml
   name: Auto‑Label Issues
   on:
     issues:
       types: [opened]
   jobs:
     label:
       runs-on: ubuntu-latest
       steps:
         - name: Add priority label
           uses: actions/labeler@v2
           with:
             repo-token: ${{ secrets.GITHUB_TOKEN }}
             configuration-path: .github/labeler.yml
   ```

2. **Define Rules** in `.github/labeler.yml`:

   ```yaml
   high-priority:
     - 'bug'
     - 'critical'
   low-priority:
     - 'enhancement'
   ```

3. **Commit** and push.  
4. **GitHub automatically labels** any new issue matching the rules.

**Result**: No manual tagging needed; the workflow runs for free on public repos.

### 3.4 Automate Spreadsheet Export with Google Apps Script

1. **Open** your Google Sheet.  
2. **Tools → Script editor**.  
3. **Paste**:

   ```javascript
   function exportToCSV() {
     var ss = SpreadsheetApp.getActiveSpreadsheet();
     var sheet = ss.getSheetByName('Data');
     var csv = [];
     var rows = sheet.getDataRange().getValues();
     rows.forEach(function(row) {
       csv.push(row.map(function(cell) {
         return '"' + cell.toString().replace(/"/g, '""') + '"';
       }).join(','));
     });
     var blob = Utilities.newBlob(csv.join('\n'), 'text/csv', 'export.csv');
     var folder = DriveApp.getFolderById('YOUR_FOLDER_ID');
     folder.createFile(blob);
   }
   ```

4. **Set a Trigger**: *Edit → Current project triggers → Add trigger* → `exportToCSV` → *Time‑driven* → *Week timer* → *Every Sunday*.  

**Result**: A fresh CSV lands in a folder automatically every week.

---

## 4. Test, Iterate, and Document

1. **Run the automation once manually** to confirm it behaves as expected.  
2. **Add logging** (e.g., `echo` statements or `Logger.log`) so you can debug later.  
3. **Create a simple README** in the repo or a shared folder that explains:
   - What the automation does.
   - How to trigger it.
   - Where outputs appear.
4. **Review** the output after a few cycles to catch edge cases.

---

## 5. Honest Limitation: Maintenance Overhead

Free tools are powerful but often lack polished UIs or dedicated support. When a platform updates its API or changes a command syntax, your scripts may break. To mitigate:

- **Version lock**: Pin specific versions in `package.json` or use explicit command names.
- **Automated health checks**: Set up a daily “health check” script that runs each workflow and sends you an email if it fails.
- **Keep documentation**: Store the exact command or script version in a comment block for future reference.

---

## 6. Wrap‑Up

Zero‑cost automation is about leveraging what you already have—free cloud services, open‑source tools, and built‑in scripting capabilities. By identifying repetitive tasks, selecting the right free tool, scripting the workflow, and maintaining clear documentation, you can:

- Cut manual effort by up to **80%** on the chosen tasks.
- Reduce human error to near zero.
- Free time for higher‑value work.

Remember: the true cost of automation is time saved, not dollars spent. Happy automating!
