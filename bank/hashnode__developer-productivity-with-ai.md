# Developer productivity with AI

# The Developer’s New Pair Programmer: Making AI Work for You, Not Against You

I used to think that "developer productivity" meant typing faster. I’d buy mechanical keyboards, learn vim keybindings, and time my commits. Then AI coding assistants arrived, and I realized I wasn’t being productive—I was just being distracted by shiny new tools.

Now, after six months of integrating AI into my daily workflow, I’ve stopped trying to automate everything and started focusing on *context*. Here is how I actually use AI to get work done, the specific tools I rely on, and the one trap that cost me three days of debugging last month.

## 1. Context is King: Stop Pasting Whole Files

The biggest mistake developers make is pasting an entire 500-line file into a chat window and asking, "Fix this bug." The AI doesn’t know your architecture, your naming conventions, or why that weird variable exists.

**My Workflow:**
1.  **Isolate the problem:** I identify the specific function or module causing the issue.
2.  **Provide the schema:** I paste the database schema or interface definitions relevant to the bug.
3.  **Ask for the diff, not the whole file:** I ask the AI to generate a patch or a specific code snippet, not a rewrite.

**Tool:** I use **Cursor** (cursor.com) for this. It’s an editor built around AI. Instead of copying and pasting, I highlight code and press `Cmd+K`. The AI sees the surrounding context automatically. It’s faster than switching between a chat window and my IDE.

**The Trade-off:** You have to trust the AI’s suggestions more than you want to. If you don’t review the code line-by-line, you will introduce subtle bugs. I’ve learned to read the AI’s output like I’m reviewing a junior developer’s pull request—skeptical but appreciative.

## 2. Boilerplate Boring Stuff: Let AI Handle the Unsexy

I don’t ask AI to write my core business logic. I ask it to write the stuff that makes me want to die.

*   **Unit tests:** I write the test case description, then ask AI to generate the Jest or PyTest code.
*   **API clients:** I paste the OpenAPI spec and ask for a typed client in TypeScript or Python.
*   **SQL queries:** I describe the data I need, and AI writes the JOINs.

**Specific Example:**
Last week, I needed to write a complex regex for validating a custom ID format. Instead of spending 20 minutes on regex101, I described the format to the AI, asked for three variations, and tested them. It took 30 seconds.

**Tool:** **GitHub Copilot** works well here because it’s integrated directly into the editor. I don’t have to leave my flow. I just press `Tab` to accept suggestions.

## 3. The "Explain This Code" Loop

When I inherit a codebase (which happens often), I don’t read the code linearly. I use AI to explain it.

**My Process:**
1.  I highlight a confusing function.
2.  I ask: "What does this function do in plain English?"
3.  I ask: "What are the side effects?"
4.  I ask: "What would happen if I removed this line?"

This turns a 2-hour code review into a 20-minute conversation.

**Tool:** **Notion AI** is surprisingly good for this if you’re documenting your work. I paste the code into a Notion page and ask the AI to summarize it. It helps me create documentation that I actually read later.

## 4. The One Honest Limitation: Hallucinated Imports

AI is great at writing code, but terrible at knowing what’s installed in your project.

I once asked AI to write a data processing script using `pandas`. It wrote perfect code. I ran it, and it failed because `pandas` wasn’t installed in the virtual environment. Then it suggested using `numpy` for a calculation that didn’t need it.

**The Fix:**
Always check the imports. Always run `pip install` or `npm install` for the libraries the AI suggests. Never assume the AI knows your project’s dependencies.

## 5. My Daily Routine (No Dates, No Trends)

Here’s how I structure my day to maximize AI productivity:

*   **Morning:** I use AI to brainstorm solutions to a tricky problem. I ask for three different approaches, then pick the one that feels most maintainable.
*   **Midday:** I use AI to write tests for the code I wrote in the morning.
*   **Afternoon:** I use AI to refactor messy code. I paste a function and ask, "How can I make this more readable?"
*   **Evening:** I use AI to write commit messages. This sounds small, but it saves me from staring at the screen wondering, "What did I actually change?"

## Final Thought

AI doesn’t make you a better developer. It makes you a better *reviewer* of code. Your job is no longer to type every character; it’s to guide the AI, verify its output, and ensure the final product is clean, testable, and maintainable.

If you’re not reviewing the AI’s work, you’re not coding—you’re just editing.
