# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I stopped paying for automation after my monthly SaaS bill reached $89 for three tools I rarely used. That was the moment I rebuilt my workflows using only free tiers, open-source software, and scripts I host myself. The result costs nothing per month, and it runs without my intervention.

Here is how I do it.

## The stack I actually use

I rely on four layers, each with a hard cost of zero:

1. **GitHub Actions** — Free for public repositories. Private repositories get 2,000 build minutes per month on the free plan, which is enough for daily or hourly jobs.
2. **n8n** — Self-hosted workflow automation. I run it on a free Oracle Cloud Always Free instance (one ARM Ampere A1 compute instance with up to 24 GB RAM and 4 OCPUs). The binary is open source, so there are no seat licenses.
3. **Make.com** — The free tier allows 1,000 operations per month. I use it only for lightweight glue between SaaS apps where I do not want to maintain a server.
4. **Cron + Python** — For anything that runs on a VPS I already pay for, a shell script and a crontab entry cost nothing extra.

## A concrete example: nightly database export

I have a small Postgres database on a VPS. Every night at 02:00, I want a dump uploaded to an S3-compatible bucket so I have off-site backups. I do not use a paid backup service.

This is the GitHub Actions workflow I use, stored at `.github/workflows/db-backup.yml`:

```yaml
name: Database Backup
on:
  schedule:
    - cron: '0 2 * * *'
  workflow_dispatch:

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install boto3

      - name: Dump and upload database
        env:
          DB_HOST: ${{ secrets.DB_HOST }}
          DB_USER: ${{ secrets.DB_USER }}
          DB_PASS: ${{ secrets.DB_PASS }}
          DB_NAME: ${{ secrets.DB_NAME }}
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          BUCKET_NAME: ${{ secrets.BUCKET_NAME }}
        run: |
          FILENAME="backup-$(date +%Y%m%d).sql"
          pg_dump -h "$DB_HOST" -U "$DB_USER" "$DB_NAME" > "$FILENAME"
          python3 - <<'PY'
          import boto3, os
          s3 = boto3.client('s3')
          filename = os.environ['FILENAME']
          s3.upload_file(filename, os.environ['BUCKET_NAME'], filename)
          print(f"Uploaded {filename}")
          PY
```

The secrets live in GitHub repository settings. The job consumes roughly three minutes of build time per run. At daily frequency, that is about 90 minutes per month—well inside the 2,000-minute free allowance.

## Where n8n fits in

For event-driven work, I self-host n8n. A typical workflow I run watches an email inbox for invoices, extracts the PDF attachment, and writes a row to a Google Sheet. Because I host n8n myself, there is no per-execution fee. The only constraint is the Oracle Cloud instance: if I run too many heavy workflows
