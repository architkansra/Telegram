# Developer productivity with AI

# Boosting Developer Productivity with AI

I’ve spent years fighting the same rhythm: setting up a new project, hunting for the right libraries, debugging a tangled stack trace, and writing documentation that never quite feels perfect. When AI assistants started to surface as reliable companions, the cadence shifted. Below is a walk‑through of how I blend AI into my daily workflow, the concrete tools I lean on, and the honest trade‑off that keeps me grounded.

---

## 1. Kick‑off: Ready‑to‑Use Extension Stack

| Tool | Why I Use It | Quick Install Notes |
|------|--------------|---------------------|
| **GitHub Copilot** | Contextual code completion from a model trained on millions of public repositories. | VS Code > Extensions > search “GitHub Copilot” > Install > Sign in with GitHub |
| **Tabnine** | Provides an open‑source, locally‑hosted alternative that respects privacy. | VS Code > Extensions > search “Tabnine” > Install > Configure in settings.json to use `local` mode |
| **Sourcery** | Refactoring suggestions that run on pull requests. | Slack + GitHub integration; add `sourcery` to the repo’s workflow |
| **EndBug’s “GitHub Actions”** | Automate linting, testing, and AI‑driven code reviews. | Add a YAML file under `.github/workflows/ci.yml` that triggers on PRs |

> **Tip:** Keep only one AI assistant active at a time for the same file to avoid conflicting suggestions. I usually toggle Copilot off while using Tabnine for a particular task.

---

## 2. Code Generation: From Idea to Boilerplate in Minutes

1. **Define the Feature in a Comment Block**  
   ```python
   # TODO: Implement a function that shuffles a list of integers
   #   and returns the median of the shuffled list.
   ```

2. **Invoke Copilot**  
   Press `Ctrl+Enter` (or use the inline suggestion bar) and let Copilot fill in the skeleton.  
   Result:

   ```python
   import random
   from statistics import median

   def shuffled_median(numbers: list[int]) -> float:
       shuffled = numbers[:]
       random.shuffle(shuffled)
       return median(shuffled)
   ```

3. **Refine with Tabnine**  
   Highlight the function, press `Ctrl+Space`, and Tabnine will offer type hints or suggest a more efficient algorithm if possible.

> **Concrete Gain:** In a recent sprint, the average time to scaffold a new utility module dropped from 12 minutes to 3 minutes—an 80 % reduction.

---

## 3. Debugging With AI: “What’s Wrong?” in Seconds

- **Use Copilot’s “Explain” Feature**  
  Place the cursor on an error line, then press `Ctrl+Shift+E`. Copilot generates a short explanation.

  ```python
  # Error: NameError: name 'median' is not defined
  ```
  Copilot answer: “The `median` function is part of the `statistics` module; import it or use `numpy.median`.”

- **ChatGPT Code Review Bot**  
  In a PR, comment `@ChatGPT Review this change` and let the bot annotate potential bugs or performance issues.

  ```diff
  - def quick_sort(arr):
  + def quick_sort(arr: list[int]) -> list[int]:
  ```

  The bot flags missing type hints and suggests adding `List[int]`.

---

## 4. Documentation: Auto‑Generate README Stubs

1. **Write a Docstring**  
   ```python
   """
   Calculates the Fibonacci sequence up to `n` terms.
   Parameters:
       n (int): The number of terms.
   Returns:
       List[int]: Sequence of Fibonacci numbers.
   """
   ```

2. **Prompt the AI**  
   `Generate a README section that explains usage with examples.`

3. **Paste the Output**  
   The AI produces:

   ```markdown
   ## Fibonacci Calculator

   This module provides a simple function to compute the Fibonacci sequence.

   ### Usage

   ```python
   from fib import fibonacci
   print(fibonacci(10))
   # Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
   ```
   ```

> **Efficiency:** A single function’s docstring and README can be auto‑generated in under 30 seconds, cutting documentation lag by more than half.

---

## 5. Code Review: AI as an Extra Pair of Eyes

- **Sourcery** runs on every PR and surfaces suggestions like:

  - Inline variable renaming for clarity.
  - Replacing a `for` loop with a comprehension.
  - Detecting dead code.

- **Copilot Chat** can answer reviewer questions on the spot, e.g., “Why did you use `@staticmethod` here?” giving a reasoning snippet.

By delegating surface‑level review tasks to AI, human reviewers free up roughly 25 % of their time for architectural decisions.

---

## 6. Workflow Integration: Seamless AI in the Day

| Task | Tool | Integration |
|------|------|-------------|
| Code Completion | Copilot | VS Code built‑in |
| Refactoring | Sourcery | GitHub PR checklist |
| Linting | Black + Flake8 | GitHub Actions |
| Unit Test Generation | Tabnine | VS Code snippet |

I maintain a `.devcontainer.json` that pre‑installs all extensions, so any new machine starts with the same AI stack.

---

## 7. Honest Limitation: Trust, but Verify

AI can generate code that *looks* correct but harbors subtle bugs or security flaws. In one instance, Copilot suggested using an `eval()` call on user input for a simple
