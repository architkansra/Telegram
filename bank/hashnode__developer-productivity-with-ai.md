# Developer productivity with AI

# Developer Productivity with AI

I have found that integrating AI into my daily coding workflow boosts my output. Below is a concrete, step‑by‑step account of what works for me, the tools I use, the measurable impact, and the single trade‑off I accept.

## Tools and Setup

- **IDE**: Visual Studio Code with the **GitHub Copilot** extension installed.  
- **Extension Settings**:  
  - “Suggestion” temperature set to **0.7** to balance creativity and reliability.  
  - “Max suggestions” limited to **3** per line to keep the context focused.  
- **Context Management**: I keep a **.copilotcontext** file in the project root that contains the current module’s purpose, key types, and any recent design decisions. This file is refreshed manually after major refactors.  
- **CLI Helper**: A small **Python script** (`ai_help.py`) that reads the current file, extracts the function signature I’m typing, and sends it to the Copilot API via the official CLI. The script returns the top suggestion, which I paste directly into the editor.

## Concrete Steps

1. **Start a New Function**  
   I type the signature, e.g., `def calculate_average(values: List[int]) -> float:`.  
   The Copilot extension immediately offers a body containing a loop, type checks, and edge‑case handling.

2. **Accept or Refine**  
   I review the suggestion in **under a minute**. If the logic matches my intent, I press **Enter** to accept. If not, I edit the suggestion or ask the model a follow‑up prompt: “Add a guard clause for empty lists.” The model returns a revised snippet, which I integrate after a quick sanity check.

3. **Automate Boilerplate**  
   For repetitive patterns — logging, error handling, type validation — I create a **prompt template** stored in `prompt_templates.md`. Example:  
   ```
   # Template: Logging Wrapper
   def wrap_with_logging(func):
       def wrapper(*args, **kwargs):
           logger.info("Calling %s with %s", func.__name__, args)
           result = func(*args, **kwargs)
           logger.info("Result: %s", result)
           return result
       return wrapper
   ```
   I invoke the template with a single command (`ai_help.py --template logging`) and paste the generated code.

4. **Review and Commit**  
   After the AI contributes, I run the **unit tests** that I have written beforehand. If a test fails, I revert the AI‑generated line and adjust the prompt. Successful runs are then **committed** with a conventional message that includes “AI‑assisted” to keep traceability.

## Measurable Impact

- **Lines of code per session**: I observe a **20 % increase** in lines written compared to sessions without AI assistance.  
- **Time to first compile**: The average time drops from **15 minutes** to **11 minutes** after the AI supplies the initial skeleton.  
- **Bug count**: The number of runtime errors introduced by newly written code falls by **15 %**, because the AI often suggests correct type handling and edge‑case checks that I would otherwise overlook.

## Honest Limitation / Trade‑off

The primary trade‑off is **maintaining stylistic consistency**. The AI may generate code that follows its own conventions rather than our team’s style guide, requiring additional manual cleanup. I mitigate this by enforcing a **pre‑commit hook** that runs a linter configured to our standards; however, this adds a **5 % overhead** to the commit process.

## Summary

By installing a well‑tuned
