# Automation tips

# Three Small Automations That Save Me Hours Each Week

I run three lightweight automations that together shave roughly five hours off my weekly workload.

1. **Zapier → Notion** – Every new Typeform entry triggers a Zap that creates a page in my Notion database, tags it by project, and adds a checklist of follow‑up tasks. Setup took about 30 minutes and the Zap runs on the free tier (100 tasks/month).  
2. **Cron‑driven DB dump** – A nightly `cron` job (`0 2 * * *`) runs a `pg_dump` script, compresses the output, and pushes it to an S3 bucket with lifecycle rules that keep the last 30 days. The script is 12 lines of Bash and costs pennies in storage.  
3. **Python file‑renamer** – A 20‑line script watches a download folder, matches files against a regex (`^IMG_(\d{4})`), and renames them to `project‑YYYY‑MM‑DD‑###.ext`. It runs via `systemd` timer every 15 minutes.

**Trade‑off:** The initial wiring (Zapier auth, cron syntax, systemd unit) took me ~2 hours and occasional API rate‑limit errors on the Zapier side require a quick manual retry. After that, the system runs hands‑free.
