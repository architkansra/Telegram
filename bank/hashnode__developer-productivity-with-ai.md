# Developer productivity with AI

# AI as a Pair Programmer: My Daily Workflow

I was staring at a 400-line legacy service written in a language I did not know well. The task was to add a single validation rule and write tests for it. Without help, that would have taken me most of a day: reading code, guessing at idioms, checking documentation, and hoping I did not break existing behavior. With an AI coding assistant, I shipped it in under two hours, including a full test suite.

Here is how I actually use AI in my daily development work, the tools I reach for, and where I draw the line.

## 1. I start with context, not just a prompt

The biggest mistake I see is treating AI like a search engine. If I paste "write a React component for a user profile" into a chat box, I get generic code that I still have to adapt. Instead, I paste the surrounding files first.

My typical workflow looks like this:

1. Open the file I am working on.
2. Select the relevant function or component.
3. Ask the assistant to explain what it does, then ask it to suggest a change.
4. Paste the assistant's suggestion into a scratch buffer, not directly into the project.
5. Run the existing test suite against the change before I commit anything.

I use GitHub Copilot and Cursor for inline suggestions inside the editor, and I keep a separate chat window (usually Claude or ChatGPT) for architectural questions that span multiple files. The editor tools handle autocomplete and small refactors; the chat tool handles "how should I structure this module?" conversations.

## 2. Boilerplate is the first thing I delegate

I do not enjoy writing the same SQL migration, Express route, or Jest setup block for the tenth time. AI is excellent at this.

Last month, I needed a Python script that reads a CSV of webhook logs, validates each row against a schema, and inserts valid rows into Postgres. I prompted the assistant with the schema definition and an example CSV row. It returned about 60 lines of working code, including error handling and a context manager for the database connection.

I did not copy it verbatim. I changed the connection string to use environment variables, swapped the validation library for the one my team already uses, and added logging. What would have been 45 minutes of typing and looking up `psycopg2` syntax became 8 minutes of review and 12 minutes of testing.

The rule I follow: if I have written the same pattern three times in the last year, I let AI write the fourth time and I review it carefully.

## 3. I use AI to explain legacy code before I touch it

Reading someone else's code is slower than writing my own. When I inherit a module with no documentation, I ask the assistant to summarize it.

I paste a function and ask: "What does this do, what are the edge cases, and what would break if I changed the timeout value?" The assistant often catches things I missed, like an off-by-one error in a loop or a dependency on a global variable that is set elsewhere.

This is especially useful for regular expressions. I once spent 20 minutes trying to decipher a validation regex for postal codes across three countries. I pasted it into the chat, asked for an explanation in plain English, and got a breakdown of each capture group. I then asked it to generate test strings that should pass and fail. That saved me from deploying a bug that would have rejected valid addresses.

## 4. Test generation is where I get the most leverage

Writing tests is the part of development I am most likely to rush. AI removes the excuse.

After I write a function, I ask the assistant to generate unit tests for it. I specify the framework my project uses (for example, pytest for Python or Vitest for JavaScript
