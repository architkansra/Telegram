# Developer productivity with AI

# Leveraging AI to Boost Developer Productivity

I have integrated an AI coding assistant into my daily workflow and seen measurable gains in speed and consistency. Below is the exact setup I use, the concrete steps that have worked for me, and the trade‑off I keep in mind.

## 1. Choose a reliable AI pair programmer  

I use **GitHub Copilot** as my primary assistant because it integrates natively with **Visual Studio Code** and **JetBrains IDEs**. The extension is installed once, and I enable it for all languages I write.  

*Tool:* GitHub Copilot (official extension)  
*Setup:* `Extensions → Copilot → Install` → sign in with my GitHub account → enable for Python, JavaScript, Go, and Rust.

## 2. Build a personal prompt library  

I keep a **Markdown file** named `ai_prompts.md` in my project’s `docs/` folder. The file contains 15 ready‑to‑copy prompts, each paired with a short description. Example entries:

```
# Prompt 1 – React component with hooks
"Write a functional React component using hooks that fetches data from a JSON API and displays a list. Include TypeScript types and a loading state."
```

```
# Prompt 5 – SQL query with pagination
"Generate a PostgreSQL query that returns the top 10 rows ordered by created_at, with pagination support for page number and page size."
```

I reference these prompts directly in the Copilot chat, which reduces the time spent formulating requests. The file is version‑controlled, so I can track changes and reuse prompts across teams.

## 3. Automate boilerplate generation  

When starting a new microservice, I ask Copilot to scaffold the file structure and a basic endpoint. In my experience:

- **Before AI:** writing a new Go service (including `main.go`, a handler, and a router) took ~45 minutes.
- **After AI:** the same scaffold was produced in ~12 minutes, after which I only needed to adjust business logic.

The steps are:

1. Open a new file in VS Code.
2. Type `/copilot` to activate the chat.
3. Paste Prompt 1 (or the relevant prompt) and press **Enter**.
4. Accept the generated code, then run `go mod tidy` to ensure dependencies are correct.

## 4. Let AI write unit tests  

For a 200‑line Python module, I asked Copilot to generate a full test suite using **pytest**. The assistant produced 80 % of the tests (≈ 120 test functions) in under 5 minutes. I then reviewed each test for correctness, fixing only a handful of edge‑case assertions.

*Tool:* GitHub Copilot Labs (test generation feature)  
*Result:* 30 % reduction in manual test‑writing time.

## 5. Use AI for documentation and comments  

I run a simple command in the Copilot chat:

```
# Prompt 12 – Docstring generation
"Generate a Google style docstring for the function `def calculate_tax(income: float) -> float:` that explains parameters, return value, and edge cases."
```

Copilot outputs a ready‑to‑paste docstring, which I paste into the source file. This habit keeps documentation up‑to‑date without additional effort.

## 6. Integrate AI into pull‑request reviews  

When a PR is opened, I let Copilot scan the diff and suggest obvious issues (e.g., missing null checks, insecure API calls). I treat these suggestions as a first‑pass filter; a human review still verifies logic and architecture. In the last month, Copilot flagged 12 minor bugs that would have been missed in a manual scan.

## 7. Honest limitation / trade‑off  

The main drawback is **accuracy**. AI suggestions can be syntactically correct but logically flawed, especially for complex algorithms or domain‑specific code. I spend additional time verifying each suggestion, which can offset the time saved in generation. Moreover
