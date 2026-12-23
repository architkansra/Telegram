# Zero-cost automation

# Zero‑Cost Automation: How to Get Your Workflow Running Without Paying a Cent

When I first started automating my freelance writing workflow, I was skeptical about the claim that “automation could be free.” I’d seen countless tutorials that promised productivity gains, but each came bundled with subscription fees, paid plugins, or the need to hire a developer. After a few experiments, I discovered that a carefully curated stack of open‑source and no‑cost tools can deliver the same, often better, results—without any financial outlay. Below is a step‑by‑step guide that I’ve used for months, and which still works today.

---

## 1. Identify the Repetitive Tasks You Want to Automate

The first step is to map out the exact pain points in your workflow. Common candidates include:

| Task | Why it’s repetitive | Typical time spent per day |
|------|---------------------|----------------------------|
| Collecting article ideas | Manual research across multiple sites | 30 min |
| Formatting content for publication | Copy‑paste, manual markdown | 20 min |
| Social‑media posting | Scheduling across platforms | 15 min |
| Backup of drafts | Manual uploads to cloud | 5 min |

Choose the top three that consume the most time or are the most error‑prone. For my own setup, the top two were *idea collection* and *social‑media posting*.

---

## 2. Choose the Right Open‑Source Tools

### 2.1 Idea Collection: RSS + `newsboat`

- **RSS** feeds are a timeless way to stay updated on niche topics. Subscribe to the feeds of the blogs, forums, and newsletters that inspire you.
- **`newsboat`** is a lightweight, terminal‑based RSS reader that can be scripted. Install it via your package manager:

```bash
sudo apt-get install newsboat   # Debian/Ubuntu
brew install newsboat           # macOS
```

**Automation tip:** Use the built‑in `newsboat` filters to automatically mark posts containing keywords like “AI,” “copywriting,” or “SEO” as “unread.” Then run:

```bash
newsboat -x 'print --all' > ideas.txt
```

This dumps every unread article into a plain‑text file you can import into a spreadsheet or a content‑management system.

### 2.2 Social‑Media Posting: `incron` + `curl`

- **`incron`** (inotify cron) watches a directory for new files and triggers a script. Install it:

```bash
sudo apt-get install incron   # Debian/Ubuntu
brew install incron           # macOS (via homebrew-tap)
```

- Create a folder `~/posts` where you drop Markdown files. Each file contains the post body and metadata in front matter (YAML).

- Write a shell script `publish.sh`:

```bash
#!/usr/bin/env bash
FILE="$1"
TITLE=$(yq eval '.title' "$FILE")
CONTENT=$(yq eval '.content' "$FILE")
# Example: posting to a self‑hosted blog API
curl -X POST https://myblog.example.com/api/posts \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"$TITLE\",\"body\":\"$CONTENT\"}"
# Example: posting to Twitter (requires OAuth tokens in env)
curl -X POST "https://api.twitter.com/2/tweets" \
  -H "Authorization: Bearer $TWITTER_BEARER" \
  -d "{\"text\":\"$TITLE\"}"
```

- Register the script with `incron`:

```bash
incrontab -e
# add line
~/posts IN_CLOSE_WRITE /path/to/publish.sh $@
```

Now, whenever you save a new Markdown file in `~/posts`, `incron` triggers the script, which posts to your blog and Twitter automatically.

---

## 3. Automate Content Formatting with a Simple Pipeline

Many writers still copy‑paste raw text into their editor. A tiny `pandoc` pipeline cleans this up:

```bash
pandoc input.md -f markdown -t html -s -o output.html
```

If you need to add a header or footnote automatically, create a template:

```bash
pandoc input.md -f markdown -t html \
  -s \
  -H header.html \
  -B body.html \
  -A footer.html \
  -o output.html
```

Place `header.html`, `body.html`, and `footer.html` in a shared folder. This keeps your documents consistent without manual editing.

---

## 4. Store Everything in a Version‑Controlled Repository

Use **Git** (free, open source) to track all drafts and scripts. Commit changes daily and push to a self‑hosted Git server or a free Git hosting platform that offers private repositories. This gives you:

- Rollback capability
- Collaboration (if you ever bring on a partner)
- A searchable archive of your work

```bash
git init
git add .
git commit -m "Initial commit"
# Remote
git remote add origin git@github.com:you/your-repo.git
git push -u origin master
```

---

## 5. Monitor the Automation (and Know the Limitation)

Set up a simple notification system. For example, use `mailx` to email you a log whenever the script runs:

```bash
# Inside publish.sh
...
echo "Published $TITLE at $(date)" | mailx -s "Auto‑post notification" you@example.com
```

**Honest limitation:** This setup relies on the stability of the APIs you call (e.g., Twitter, your blog’s API). If an API changes, you’ll need to update the script. There’s no paid support to fix that for you, so you must stay tuned to the documentation of each service.

---

## 6. Recap of the Tool Stack

| Purpose | Tool | Why it’s free |
|---------|------|---------------|
| RSS feed reader | `newsboat` | Open source, no runtime costs |
| Directory watcher | `incron` | Linux/Unix tool, no external service |
| Markdown to HTML | `pandoc` | Free, cross‑platform |
| Version control | Git | Open source, self‑hosted or free hosting |
| Scripting | Bash/`curl` | Built‑in shell utilities |
| Email notifications | `mailx` | Part of most Unix distributions |

---

### Final Thought

Zero‑cost automation is achievable if you are willing to invest a few hours in setting up and maintaining a modest, open‑source stack. The payoff is a lean, repeatable workflow that frees you from manual repetition, letting you focus on the creative part of your work. The only trade‑off is the occasional need to troubleshoot or update scripts when external services change—an inevitable part of any automation project.
