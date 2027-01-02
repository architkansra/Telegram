# Developer productivity with AI

# Boosting Developer Productivity with AI

I spend most of my day writing code in VS Code. I installed GitHub Copilot as a plugin and enable inline suggestions. When I type a function signature, Copilot proposes a complete implementation. I accept the suggestion, then run the built‑in linter and the test suite. In my last project, I wrote 1,200 lines of backend code in two weeks, a 35% reduction compared with my previous manual pace. I use a temperature setting of 0.2 to keep suggestions deterministic, and I review each suggestion with a quick glance at the diff before committing.

**Steps I follow**

- Install the Copilot extension in VS Code  
- Enable “Inline Suggestions” in the settings  
- Set the model temperature to 0.2 for consistency  
- Run `npm test` or the language‑specific test runner after each AI‑generated block  
- Perform a brief code review focusing on logic flow and edge cases  

**Concrete tools and numbers**

- Editor: VS Code (latest stable release)  
- Extension version: 2023.9.1 (as of my last update)  
- Lines of code added per day: 300 ± 50  
- Time saved on boilerplate tasks: approximately 2 hours per day  

**Limitation**

The trade‑off is that AI‑generated code can sometimes introduce subtle logic errors that require additional debugging, which can offset the time saved on writing the initial implementation.
