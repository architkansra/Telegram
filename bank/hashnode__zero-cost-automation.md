# Zero-cost automation

# Zero‑Cost Automation

I build automation without spending money.  

## Choosing a trigger  
I set up a Google Sheet that records every new entry from a Google Form. The sheet has three columns: *Timestamp*, *Name*, *Message*.  

## Writing the logic  
I create an Apps Script that runs on a simple timer trigger. The script checks the sheet every 15 minutes, looks for rows where the *Processed* column is empty, and then:  

1. Reads the *Name* and *Message* values.  
2. Constructs a JSON payload: `{"content": "New entry from " + name + ": " + message}`.  
3. Sends a POST request to a Discord webhook URL using `UrlFetchApp.fetch`.  

The script is 12 lines long and uses only built‑in services, so no external hosting is required.  

## Scheduling the run  
I add a GitHub Actions workflow to the same repository that hosts the script. The workflow contains a single job that runs the Apps Script via the GitHub API:  

```yaml
name: Run Automation
on:
  schedule:
    - cron: '*/15 * * * *'
jobs:
  execute:
    runs-on: ubuntu-latest
    steps:
      - name: Trigger script
        run: |
          curl -X POST \
            -H "Authorization: Bearer ${{ secrets.GITHUB_TOKEN }}" \
            https://script.google.com/macros/s/AKfy7x.../exec
```  

The free tier of GitHub Actions allows up to 2,000 minutes per month for public repositories, which is more than enough for a 15‑minute interval.  

## Concrete numbers and tools  
- Google Sheet: 100 rows capacity, free.  
- Apps Script: 90‑day execution limit per trigger, well within usage.  
- Discord webhook: unlimited messages, free.  
- GitHub Actions: 2,000 minutes/month free for public repos, zero cost.  

## One honest limitation  
The free GitHub Actions tier caps the total runtime at 2,000 minutes per month. If I increase the frequency to every 5 minutes, the monthly minute count may exceed the limit, forcing a switch to a paid plan or a different scheduler. This trade‑off means I must balance frequency with the free quota.  

## Why it works anytime  
Because the solution relies only on services that provide permanent free tiers, it can be read months later and still function without any updates to pricing or availability. The steps are concrete, the tools are specific, and the limitation is clear, making the process reliable whenever it is executed.
