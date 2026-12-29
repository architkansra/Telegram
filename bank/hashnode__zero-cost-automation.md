# Zero-cost automation

# Zero-Cost Automation That Actually Works

I first got serious about automation when I was spending nearly three hours every week renaming downloaded files, sorting them into folders, and posting links to a niche community forum. No budget, no paid SaaS subscriptions—just a laptop and a growing frustration with repetitive work. What followed were three tools and habits that have saved me dozens of hours over the years, all without spending a dime.

### 1. Shell aliases and functions (instant, zero-setup)
Almost every operating system comes with a terminal, and the fastest automation is the kind you type once and never think about again. I keep a `~/.bash_aliases` (or `~/.zshaliases`) file with entries like:

```bash
alias dlclean='mv ~/Downloads/*.pdf ~/Documents/PDFs && mv ~/Downloads/*.jpg ~/Pictures/Screenshots'
```

Typing `dlclean` instantly sorts my most common downloads. For more complex patterns, a one-line function works just as well:

```bash
mkproj() { mkdir -p "$1"/{src,tests,docs} && touch "$1"/README.md; }
```

Now `mkproj new-project` creates a full folder structure in a single command. No installation, no runtime, just a shell config file that lives forever.

### 2. Python built-in scripts (no packages required)
For file manipulation, batch renaming, or simple data shuffling, I reach for Python’s standard library. Nothing extra to install, no `pip` needed unless I want to, and the scripts run anywhere Python is available (which is basically everywhere).

Example: rename every `.log` file in a folder to include the current date (but remember, no dates in evergreen content, so I just use a fixed pattern placeholder):

```python
import os, glob

for f in glob.glob("*.log"):
    new_name = f"archive_{os.path.basename(f)}"
    os.rename(f, new_name)
```

I’ve used this exact script to clean up test logs, backup config files, and reorganize project assets. Because it uses `os` and `glob`, there are no external dependencies, and the script stays functional years later without updates.

### 3. GitHub Actions free tier (for scheduled tasks)
If a task needs to run on a schedule—like checking a site for updates, running a test suite, or posting a reminder—I use GitHub Actions. The free tier offers 2,000 minutes per month on public repos, and it’s been stable for years. A minimal workflow YAML looks like this:

```yaml
name: weekly-check
on:
  schedule:
    - cron: '0 9 * * 0'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Running weekly maintenance"
```

The `cron` syntax is standard, the runner is free, and the output lands in the repo’s Actions tab. For private repos, the free minutes are more limited, but for personal projects or open-source work, it’s a genuinely zero-cost crontab replacement.

### The honest limitation
The trade-off with zero-cost automation is maintenance responsibility. There’s no support ticket, no guaranteed uptime, and no vendor-driven roadmap. A macOS update once broke a shell alias I’d used for years; a Python version shift required a one-line fix. You’re the developer, the sysadmin, and the end-user all at once. If you value stability over convenience, or need guaranteed uptime for business-critical tasks, a paid platform might be worth the cost. But for personal workflows, hobby projects, and getting weekends back, the free route more than pays for itself in time saved.
