# Developer productivity with AI

# My AI-Augmented Developer Workflow

I keep three windows open while I write code: my IDE, a terminal, and an AI chat. I do not use AI to replace my thinking. I use it to remove the typing and the context-switching that slow me down.

## The tools I reach for

I use three categories of tools, depending on the sensitivity of the code:

- **Inline completions:** GitHub Copilot or Cursor inside VS Code for suggesting the next block as I type.
- **Local model:** Ollama running a code-focused model when I work with proprietary code I cannot send to a cloud API.
- **Chat interface:** A general-purpose model for architecture questions, test generation, and explaining unfamiliar code.

## How a task actually goes

Here is the loop I follow for a typical feature.

### Step 1: Write the intent as a comment
