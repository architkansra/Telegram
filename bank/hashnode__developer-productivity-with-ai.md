# Developer productivity with AI

# Developer Productivity with AI

I use AI pair‑programming tools to keep my code flowing while I focus on problem solving. In my daily workflow I rely on **VS Code** with **GitHub Copilot**, and I also experiment with **Tabnine** for offline suggestions.

**Steps I follow**

1. Install the Copilot extension from the VS Code marketplace and sign in with my GitHub account.  
2. Enable the inline suggestion feature; the extension shows a faint hint as I type.  
3. When a suggestion appears, I press <kbd>Tab</kbd> to accept or <kbd>Enter</kbd> to insert it directly.  
4. I run the unit tests that I have written for the function to verify that the generated code behaves as expected.  
5. If the suggestion is off, I edit the line manually and the tool learns from my correction.

**Concrete impact**

On a typical feature that requires about 2 hours of hand‑written boilerplate, the AI suggestions cut the time I spend on repetitive code by roughly 30 % (about 45 minutes). In a recent sprint I logged 12 hours of development time, and the AI‑assisted portion accounted for 8 hours of that work, leaving more bandwidth for architecture discussions and performance tuning.

**Tool specifics**

- **VS Code**: I keep the editor lightweight, with only the essential extensions installed, which keeps startup time under 2 seconds.  
- **GitHub Copilot**: Uses the GPT‑4 model; I configure the “suggestion frequency” to “medium” to avoid constant interruptions.  
- **Tabnine**: I run it in offline mode on my laptop, which eliminates any network latency when I’m on a spotty connection.

**Limitation**

The trade‑off is that the AI can sometimes propose incorrect API usage or outdated syntax. When that happens, I need to spend extra minutes reviewing and correcting the suggestion, which can offset part of the time saved. This occasional manual correction is the main limitation I accept for the productivity boost.
