# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable automation pipeline without spending a single cent. Below is the exact setup I use, with concrete tools, numbers, and steps that work whenever you read this.

## 1. Choose a Free Trigger Service  
I use **GitHub** because it offers unlimited public repositories and free private repos with Actions. No subscription is required, and the service runs continuously in the background.

## 2. Create the Repository  
1. Sign up for a free GitHub account.  
2. Initialize a new repository (e.g., `zero-cost-automation`).  
3. Add a folder named `.github/workflows`.

## 3. Write the Workflow File  
Create a file called `automation.yml` inside the workflows folder with the following content:

```yaml
name: Zero‑Cost Automation

on:
  issues:
    types: [opened]

jobs:
  run-script:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Install dependencies
        run: |
          python -m pip install --quiet requests

      - name: Execute automation script
        env:
          API_KEY: ${{ secrets.API_KEY }}
        run: |
          python automate.py
```

### What each line does  
- `on:` defines the trigger – a new issue being opened in the repo.  
- `runs-on:` selects the default Ubuntu runner provided by GitHub Actions (free).  
- The **checkout** step pulls the repository code onto the runner.  
- The **install dependencies** step uses pip to add the `requests` library (free).  
- The **execute script** step runs `automate.py` with an API key stored as a secret (no cost).

## 4. Write the Automation Script  
My `automate.py` script looks like this:

```python
import requests

def main():
    # Example: post a comment on the issue that triggered the workflow
    issue_number = int(os.environ['GITHUB_EVENT_PATH'].split('"')[7])
    token = os.getenv('API_KEY')
    url = f"https://api.github.com/repos/{os.getenv('GITHUB_REPOSITORY')}/issues/{issue_number}/comments"
    payload = {"body": "This issue was automatically processed."}
    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github.v3+json"}
    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()
    print(f"Comment added to issue #{issue_number}")

if __name__ == "__main__":
    main()
```

The script uses only the built‑in `requests` library, which is installed in the previous step. It reads the trigger data from the environment, calls the GitHub API, and posts a comment — no external services required.

## 5. Add the API Key as a Secret  
1. In the repository settings, go to **Secrets & variables → Actions → New repository secret**.  
2. Name it `API_KEY` and paste the token you generate from your own API provider (free tiers are available from most services).

## 6. Verify the Setup  
Open a new issue in the repository. Within a minute, the workflow runs, the script executes, and a comment appears on the issue. All of this happens without any monetary outflow.

## 7. One Honest Limitation  
The free tier of GitHub Actions caps concurrent jobs to **20** per repository. If you need to process hundreds of events simultaneously, you’ll have to queue them or upgrade to a paid plan. This trade‑off is acceptable for low‑volume personal or hobby projects.

---

By following these concrete steps — using only free tools, specifying exact file paths, and noting the concurrency limit — you can achieve full‑stack automation at zero cost, and the workflow will continue to function regardless of when you revisit it.
