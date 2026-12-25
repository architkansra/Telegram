# Zero-cost automation

# Zero-Cost Automation: The Free Stack I Use Every Day

I automate three repetitive tasks before I check email each morning. None of them cost money.

The setup runs on a combination of free tiers and self-hosted tools I already own. Here is exactly what I use, what it costs, and how I put it together.

## The tools

I rely on four pieces:

- **GitHub Actions**: 2,000 free minutes per month for public repositories, enough to run scheduled scripts and deploy small jobs.
- **n8n**: Self-hosted on a Raspberry Pi I already use for other things. The community edition is free, and I run it in Docker with a simple `docker-compose.yml`.
- **Google Apps Script**: Free with a Google account. Good for reading and writing Google Sheets, sending Gmail, and triggering on time-based triggers.
- **Cron + Python**: A basic Linux box (an old laptop running Ubuntu) handles local file backups and log rotation with standard cron entries.

Total cash spent: zero.

## A concrete workflow: price monitoring

The automation I trust most is a price monitor for a product page I check regularly. Instead of visiting the site manually, a Python script runs every six hours and emails me if the price drops below a threshold.

Here is the step-by-step:

1. **Write the scraper.** A 40-line Python script uses `requests` and `BeautifulSoup` to pull the price element from the page and compare it to a number stored in a JSON file.
2. **Store credentials.** I keep the email password in GitHub Secrets, never in the code itself.
3. **Create the workflow.** A `.github/workflows/price-check.yml` file tells GitHub Actions to run the script on a `schedule` cron: `0 */6 * * *`.
4. **Send the alert.** If the condition is met, the script sends an email through SendGrid’s free tier (100 emails per day). I could also use Gmail via Apps Script if I preferred.
5. **Commit and push.** Once the workflow file is in the repository, GitHub handles the rest. I only open the email when the price actually changes.

The entire setup took about 90 minutes the first time. After that, it runs without intervention unless the website changes its HTML structure.

## Another example: daily backup

On the old laptop, a cron job runs at 2:00 AM every day:

```
0 2 * * * /home/user/scripts/backup.sh >> /home/user/logs/backup.log 2>&1
```

The bash script compresses my documents folder with `tar`, copies the archive to an external drive, and deletes backups older than 30 days. It costs nothing beyond the electricity the laptop already draws.

## The honest limitation

Free tiers come with trade-offs. The biggest one I have hit is reliability without support. When GitHub Actions changes its runner image or a website updates its markup, my scraper breaks silently. I do not get an alert unless I build one, so I have learned to add a heartbeat email—even when nothing changes—so I know the automation is still alive. The other trade-off is time: zero-cost automation usually means spending more of your own time debugging instead of paying for a managed service.

## What to automate first

Start with a task you do manually at least twice a week. If it takes five minutes each time and you do it 10 times a month, that is 50 minutes you can reclaim. Pick one tool from the list above, write a script that handles the repetitive part, and put it on a schedule. You do not need a budget to remove drudgery from your workflow; you just need a repeatable trigger and a place to run the code for free.
