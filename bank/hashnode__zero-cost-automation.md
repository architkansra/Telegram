# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation pipeline that runs without any monetary outlay, using only freely available services. The entire system lives inside a single GitHub repository, and every component is free to use.

**1. Language and libraries**  
I write the core logic in Python 3.11. The script relies on the `requests` library to fetch data, `pandas` for lightweight data manipulation, and the built‑in `schedule` module to define recurring jobs. All packages are installed from the standard PyPI repository with a single `pip install -r requirements.txt` command.

**2. Hosting and trigger**  
The script is stored in a GitHub repository. I enable GitHub Actions, which provides unlimited free minutes for public repositories and generous limits for private ones. A workflow file (`.github/workflows/trigger.yml`) watches the `main` branch. Whenever I push a tiny marker file named `run.txt` to the branch, the workflow executes the Python script. This push is performed by a second, even simpler GitHub Action that runs on a free “schedule” event, ensuring the marker file appears once every 24 hours without any external cron daemon.

**3. Execution environment**  
The GitHub Actions runner provides a Linux environment with pre‑installed Python. The script runs in a clean container each time, guaranteeing reproducibility. Output is written to a CSV file in the repository’s `data/` directory. The file size stays well under the 100 MB limit for Git LFS, so no extra storage costs arise.

**4. Monitoring and alerts**  
I add a single line at the end of the script that creates a tiny JSON file indicating success or failure. A third GitHub Action checks for the presence of this file after the main run and posts a comment on the repository’s Issues page if the run failed. This gives me immediate visibility without paying for a monitoring service.

**5. Concrete steps I follow**  

- Write the Python script and place it in `src/main.py`.  
- Create `requirements.txt` with the three libraries listed above.  
- Add `.github/workflows/trigger.yml` that runs `python src/main.py` when the `run.txt` file is present.  
- Add `.github/workflows/push-marker.yml` that creates `run.txt` and pushes it to the `main` branch using the `actions/checkout` and `git` commands.  
- Commit and push the entire repository to GitHub.  

**6. Honest limitation**  
The biggest trade‑off is that the system depends on GitHub Actions’ free tier. If the repository receives a high volume of unrelated pushes, the free minutes can be exhausted, causing the automation to stop until the quota resets. This means I must keep the repository tidy and avoid unnecessary commits that could burn the free minutes. In practice, the limit is generous enough for a low‑frequency task, but it remains a hard ceiling.

Overall, this setup delivers fully automated data collection and reporting without spending a single cent, relying solely on free developer tools and the generous limits of a major code‑hosting platform.
