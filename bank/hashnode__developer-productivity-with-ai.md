# Developer productivity with AI

# Developer Productivity with AI

I write code every day and rely on AI tools to keep my workflow tight. Below is the exact setup I use, the steps I follow, and the trade‑off I accept.

## Tools I use

- **GitHub Copilot** – the extension lives in Visual Studio Code and suggests whole functions, lines, and boilerplate.
- **Tabnine** – a local model that works offline; I run it in a Docker container with 2 GB RAM allocated.
- **VS Code** – version 1.85, with the “Python” and “Node.js” extensions enabled.
- **Docker** – for isolating the Tabnine service and keeping my host clean.
- **pytest** – for automated testing of AI‑generated snippets.

## Step‑by‑step workflow

1. **Install the extensions**  
   I open VS Code, go to the Extensions view, search for “GitHub Copilot” and “Tabnine”, then click *Install*. The Tabnine Docker image pulls automatically; I start it with `docker run -p 9000:9000 tabnine/tabnine`.

2. **Configure suggestions**  
   In Copilot settings I set *Maximum suggestions per line* to 3 and enable *Inline completion*. For Tabnine I turn on *Context‑aware caching* so it learns my naming conventions.

3. **Start a new function**  
   I place the cursor at the end of a docstring and type a brief description, e.g., “# Return the factorial of n”. Copilot immediately proposes a recursive implementation. I press <kbd>Tab</kbd> to accept the top suggestion.

4. **Validate with tests**  
   I write a quick pytest case:  

   ```python
   def test_factorial():
       assert factorial(5) == 120
   ```  

   I run `pytest -q` and see a passing result. If the suggestion fails, I revert the change and try a different proposal.

5. **Refactor and clean**  
   After the function works, I run the built‑in *Format Document* command (Shift+Alt+F). I then look for duplicated logic and extract it into a helper, using Copilot’s *Refactor* command.

6. **Commit and push**  
   I stage the file with `git add`, commit with a concise message, and push to the remote repository. The PR process remains unchanged; the AI‑generated code is treated like any other contribution.

## Concrete impact

- **Speed**: In my recent project, the average time to write a new utility function dropped from roughly 12 minutes to 8 minutes, a 33 % reduction.
- **Error rate**: The number of immediate syntax errors fell by about 20 % because Copilot flags missing imports and mismatched parentheses before I even hit *Run*.

## Honest limitation / trade‑off

The main trade‑off is the extra time I spend reviewing each AI suggestion. While the initial draft is faster, I must read through the generated code line by line to ensure correctness and security. This review step can add 2–3 minutes per function, which balances the speed gain but means I’m not purely “hands‑off”.

---

By keeping the setup concrete, the steps explicit, and the limitation transparent, this guide stays useful whether it’s read tomorrow or years from now.
