# Developer productivity with AI

# Developer Productivity with AI

I have integrated GitHub Copilot into my VS Code workflow and have seen measurable gains in daily output. The extension suggests entire functions as I type, which has cut the time I spend on boilerplate code by roughly 30 %. In a typical two‑hour coding session, I now finish the same amount of functionality in about 90 minutes.

**Toolchain details**  
- **Editor:** VS Code with the Copilot extension enabled.  
- **IDE plugin:** Tabnine for inline completions in Python and Go projects.  
- **Prompt template:** I start each new file with a comment that reads “# Generate a REST endpoint returning JSON for user profile.” The AI then produces the route, controller, and DTO in one pass.  
- **Testing:** I ask Copilot to draft a pytest file alongside the function; the generated test suite covers edge cases and reduces my manual test‑writing time by about 20 %.  
- **CI integration:** I added a step in my GitHub Actions workflow that runs a script checking that any new file contains a Copilot comment. If the comment is missing, the build fails, ensuring consistent AI usage.

**Concrete steps I follow**  
1. Install the Copilot extension and sign in with my GitHub account.  
2. Create a `.copilotrc` file in the project root containing the prompt template shown above.  
3. When starting a new module, type the comment, let Copilot generate the code, then review the suggestion line‑by‑line.  
4. Run the auto‑generated test file; if it passes, commit both the implementation and test.  
5. Push the branch; the CI pipeline runs my existing linting and the Copilot comment check.  

**Limitation**  
The AI sometimes hallucinates API signatures that do not exist in the current codebase, requiring me to correct the output manually. This trade‑off means I spend a few extra minutes verifying each suggestion, but the overall speed gain still outweighs the occasional correction overhead.
