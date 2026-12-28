# Developer productivity with AI

# Developer Productivity with AI

I have built a workflow that leverages AI to cut down repetitive coding tasks and keep my focus on problem solving. The core of my setup is a VS Code environment with the GitHub Copilot extension enabled. Copilot is configured to suggest entire functions, not just single lines, and I accept its proposals with the Tab key.

**Step 1 – Enable AI‑assisted completions**  
- Install the GitHub Copilot extension from the VS Code marketplace.  
- In the settings JSON, set `"github.copilot.enable": true` and `"github.copilot.suggest.enabled": true`.  
- Set `"editor.tabSize": 4` and `"editor.insertSpaces": true` to match my project style.

**Step 2 – Define reusable prompt patterns**  
- Create a `.copilotconfig` file in the project root that contains comment templates such as `/* @function calculateTotalPrice(items) */`.  
- When I type the comment, Copilot fills the function signature and body automatically. This reduces the average time to write a new utility function from 10 minutes to about 3 minutes.

**Step 3 – Automate boilerplate generation**  
- I run a small Python script (`gen_tests.py`) that reads the current module names and generates a corresponding test file with pytest fixtures.  
- The script is invoked after each commit and creates roughly 30 new test files per week, covering 85 % of the new code paths.

**Step 4 – Review and edit AI output**  
- I allocate a fixed 15‑minute block after each coding session to review Copilot suggestions.  
- During this block I check for type mismatches, missing error handling, and API contract compliance.  
- On average, I correct about 12 % of the suggestions, which improves the overall code quality.

**Step 5 – Track productivity metrics**  
- I use the GitLens extension to monitor daily commit count and average lines added per commit.  
- My typical day shows 8 commits with an average of 45 added lines, a 20 % increase compared with the period before AI assistance.

### Honest limitation

The main trade‑off is that Copilot sometimes hallucinates API signatures, especially with newer libraries. I must manually verify each suggestion, which adds a small amount of overhead and occasional debugging time. This is the single drawback I accept for the speed gains.

Overall, the combination of AI‑driven completions, automated test generation, and disciplined review has consistently lifted my development throughput while keeping the codebase maintainable.
