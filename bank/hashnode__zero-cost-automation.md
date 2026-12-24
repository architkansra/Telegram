# Zero-cost automation

# Zero‑Cost Automation: A Practitioner’s Blueprint

I have built a system that moves data, triggers actions, and syncs services without paying a cent. The whole pipeline runs on free tiers and open‑source tools, and it has saved me countless manual hours.

## Overview of the Stack  

- **Google Forms** – collects raw input.  
- **n8n (self‑hosted on a Raspberry Pi)** – orchestrates the workflow.  
- **Google Sheets** – temporary storage for parsed data.  
- **GitHub Actions** – builds a static site from the sheet.  
- **GitHub Pages** – hosts the final site for free.  

Each component is free to use, and the only cost is the time I spend maintaining the Raspberry Pi (power consumption ≈ 5 W).

## Step‑by‑Step Implementation  

1. **Create a Google Form** with the fields you need (e.g., name, email, message).  
2. **Enable the Form’s webhook** (Google provides a “POST” URL).  
3. **Set up n8n** on the Pi:  
   - Install Docker (`curl -fsSL https://get.docker.com | sh`).  
   - Pull the n8n image (`docker run -d --name n8n -p 5678:5678 n8nio/n8n`).  
   - Open the UI at `http://<pi‑ip>:5678` and log in.  
4. **Build the workflow**:  
   - Add an “Webhook” node set to “POST”.  
   - Connect a “Google Sheets” node (use the free “Create Spreadsheet” option).  
   - Add a “Formatter” node to clean the data (e.g., trim whitespace).  
   - End with a “GitHub” node that triggers a workflow dispatch.  
5. **Configure the GitHub Action** (in `.github/workflows/deploy.yml`):  

   ```yaml
   name: Deploy Site
   on:
     workflow_dispatch:
   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install gspread oauth2client
         - name: Pull data from Sheet
           run: python fetch_data.py
         - name: Build site
           run: python build_site.py
         - name: Deploy to GitHub Pages
           uses: peaceiris/actions-gh-pages@v3
           with:
             github_token: ${{ secrets.GITHUB_TOKEN }}
   ```

6. **Write `fetch_data.py`** (≈ 30 lines) to pull the latest rows from the sheet and write them to a JSON file.  
7. **Write `build_site.py`** (≈ 40 lines) to read the JSON, generate HTML pages with a simple Jinja2 template, and commit the changes back to the repo.  

## Concrete Numbers  

- **Form submissions processed per month:** 80 entries.  
- **Average processing time per entry:** 0.15 seconds (n8n + API calls).  
- **Total compute time per month:** < 2 minutes, well under the 2,000 minute free quota of GitHub Actions.  
- **n8n workflow executions:** 80 per month, staying under the free 1,000‑execution limit.  
- **Rasp
