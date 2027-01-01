# AI workflows

# AI Workflows

I have built a repeatable AI‑enhanced writing pipeline that turns raw ideas into polished articles with minimal manual effort. The system runs on a modest laptop and relies on a handful of tools that I can describe concretely.

**1. Idea capture**  
I use a plain‑text markdown file in Obsidian to jot down headlines, bullet points, and source links. Each note follows a three‑section template:  
- **Topic** – a single sentence that states the core question.  
- **Key points** – three to five numbered items, each limited to 20 words.  
- **References** – URLs or citation numbers.  

The file is automatically synced to a cloud folder via the Obsidian sync feature, so the same file is available on any device.

**2. Prompt engineering**  
Before sending a request to the language model, I generate a prompt that includes the three‑section template and a fixed instruction block:  

```
You are an expert writer. Expand each key point into a paragraph of 120‑150 words, keep the tone neutral, and embed a citation from the provided references. Do not add unrelated content.
```  

I store the prompt in a small Python script (`prompt_builder.py`) that reads the markdown file, inserts the current context, and writes the final prompt to a temporary file.

**3. Model execution**  
I run a 7‑billion‑parameter Llama‑style model locally using the `llama.cpp` binary. The command I use is:  

```
./main -m model.gguf -p prompt.txt -n 128 -c 2048 -temp 0.7 -b 512 -t 4
```  

The process takes roughly 45 seconds per article on my hardware, and the output is saved as a markdown file with the same base name as the input.

**4. Post‑processing**  
I run a lightweight Python script (`clean_up.py`) that:  
- Checks word count (target 120‑150 words per paragraph).  
- Verifies that each paragraph contains at least one citation.  
- Replaces any repeated phrases with synonyms using a thesaurus API.  

The script also adds a header with the article title and a footer containing a short author bio that I pre‑write.

**5. Publishing workflow**  
The final markdown file is pushed to a GitHub repository via a simple `git add . && git commit -m "Publish article: <title>" && git push` command. A GitHub Actions workflow then converts the markdown to the Telegraph format using the `telegraph-api` Python package and publishes it automatically.

**Tools and numbers at a glance**  
- Obsidian (markdown notes)  
- Python 3.11 (scripting)  
- `llama.cpp` (local model inference)  
- `git` (version control)  
- GitHub Actions (automated publishing)  

**Trade‑off**  
The main limitation is the initial setup time: configuring the local model, writing the prompt scripts, and integrating the publishing pipeline required about 8 hours of work. Once in place, the workflow saves roughly 30 % of the time I would spend manually researching, drafting, and formatting each piece, but the upfront investment is non‑trivial and may deter users who prefer a fully cloud‑based solution.
