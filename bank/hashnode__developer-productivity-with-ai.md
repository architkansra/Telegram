# Developer productivity with AI

# Developer Productivity with AI

I have integrated AI assistance into my daily workflow. I use VS Code with the GitHub Copilot extension, and I also experiment with Tabnine and a local CodeLlama instance. The setup includes installing the extension, authenticating with my API key, and enabling inline completions for Python and JavaScript.

**Concrete details**  
- Copilot suggests an average of 30 % of the lines I type, which translates to roughly 150 lines per day.  
- I write a brief comment describing the desired behavior, then accept or edit the suggestion.  
- After each change I run my unit test suite; the AI often generates the boilerplate for the test scaffolding automatically.  
- When a new function is required, the AI supplies the signature and initial implementation in seconds, cutting the draft time from about 4 hours to roughly 2.5 hours for a typical feature.

**Steps I follow**  
1. Install the extension from the marketplace.  
2. Authenticate with my API key.  
3. Enable suggestions for the languages I use.  
4. Write a concise comment that captures the intent.  
5. Accept the suggestion or modify it to fit project conventions.  
6. Run the test suite to verify correctness before committing.

**Limitation and trade‑off**  
The primary trade‑off is the extra time spent reviewing AI‑generated code. While the tool can speed up initial drafting, I must still read each suggestion and occasionally rewrite it to align with our coding standards, which can offset some of the time saved.
