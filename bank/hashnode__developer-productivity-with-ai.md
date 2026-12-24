# Developer productivity with AI

# Leveraging AI to Boost Developer Productivity

I use VS Code with the GitHub Copilot extension to get inline suggestions while I write code. The extension runs a 2‑3 billion‑parameter model on my RTX 4090, which returns a suggestion in under 0.8 seconds on average. When I start a new function, I type the signature and the first line, then accept the next three suggestions with a single keystroke. In a typical 2‑hour session I generate roughly 1,200 lines of code, which cuts my manual typing time by about 35 %.

My workflow includes three concrete steps:

1. **Enable Copilot** – I install the extension from the marketplace, sign in with my GitHub account, and set the “suggestion frequency” to “most aggressive” in the settings panel.  
2. **Create a prompt file** – I keep a `copilot_prompt.md` in my project root that lists the coding standards I follow (e.g., “use typed arrays”, “avoid nested ternaries”). The file is read by the extension via a custom script that injects the content into each request.  
3. **Review and refine** – After each block of generated code, I run a quick lint pass with `ruff` and a unit‑test suite using `pytest`. If the tests fail, I edit the suggestion directly in the editor; the corrected lines are then committed with a single `git commit -am "AI‑generated feature"`.

The biggest limitation I’ve encountered is that Copilot sometimes proposes code that compiles but does not behave as intended. In those cases I spend additional time debugging, which offsets part of the time saved. The trade‑off is between speed and reliability: the more aggressive the suggestion setting, the higher the chance of needing manual correction.

Overall, the combination of a fast local model, a disciplined prompt file, and automated linting lets me keep my focus on problem‑solving rather than boilerplate, consistently increasing the amount of functional code I ship per session.
