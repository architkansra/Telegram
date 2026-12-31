# Developer productivity with AI

# AI in My Developer Workflow: What Actually Saves Time

The first time I let an AI write a production function, I spent an hour debugging a variable name it invented. It looked correct, compiled fine, and returned the wrong data because it hallucinated a method on a standard library object. That taught me the rule I still follow: AI writes drafts, I write contracts.

## Tools I Use Daily

- **GitHub Copilot** inside VS Code for inline completions.
- **Cursor** for multi-file refactors and chat-based code generation.
- **Claude or ChatGPT** for architecture decisions and explaining legacy code.

I accept roughly one in three inline suggestions. The rest I reject or rewrite.

## A Typical Morning

1. Open a ticket. Paste the acceptance criteria into the chat sidebar. Ask for a file structure and interface definitions.
2. Let Copilot autocomplete the repetitive parts: API mappers, validation schemas, test mocks. What used to take twenty minutes now takes two.
3. Run the code. When it breaks, copy the stack trace into the chat and ask for likely causes. I verify each suggestion against the actual repository before pasting.
4.
