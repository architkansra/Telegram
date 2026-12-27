# AI workflows

# A Repeatable AI Workflow for Solo Researchers

I start every session by opening a plain‑text outline in a markdown file. It’s a habit that keeps the output grounded and makes it easy to swap tools without re‑doing the structure. Below that, I keep a small, living prompt library—about 40 entries saved as .txt snippets—covering tasks like summarization, data extraction, and tone adjustment. Each snippet was built by me, iteratively, over several weeks, and I rarely need to search for a new prompt because the ones I have match the kinds of problems I actually face.

My typical workflow looks like this:

1. **Input capture** – I paste raw material (notes, a PDF, a dataset dump) into the context window. I aim for under 8,000 tokens so the model stays within its window without truncation.
2. **Prompt selection** – I choose a saved prompt that matches the task, or I modify one on the fly. For a recent piece, I used a 3‑step prompt that first extracts key arguments, then synthesizes them into a draft, and finally checks for internal consistency.
3. **Iterative refinement** – I run the output through two quick checks: a factual verification step (I cross‑cite against the source material) and a tone check against the target voice. This usually takes two to three rounds before the draft feels ready.
4. **Export** – I copy the final text into my writing project and add citations, section breaks, and any formatting I need.

**Numbers that matter to me:** I can draft a 1,000‑word section in under 20 minutes of model time, and I spend about three hours a week tuning prompts and verifying outputs. My context‑window ceiling is currently 32,000 tokens, which lets me work with a full chapter of notes in a single pass.

**One honest limitation:** The model sometimes hallucinates facts or over‑confidently cites sources that aren’t in the original material. I’ve made it a non‑negotiable step to triple‑check any claim that will appear in a published piece, which adds roughly five minutes per 500 words but saves me from having to retract work later.

The whole routine takes me roughly 45 minutes from start to a draft ready for my own editing, and because it’s built on plain‑text files and interchangeable prompts, I can shift between a local open‑source model and a cloud API without re‑working the pipeline. It’s not flashy, but it’s consistent, and that’s what lets me keep producing without the workflow itself becoming a bottleneck.
