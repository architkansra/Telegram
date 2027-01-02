# Developer productivity with AI

# Developer Productivity with AI: A Sustainable Workflow

I’ve been writing code for years, and over the last several months, the way I approach daily tasks shifted more than it did in the previous decade. The change wasn’t magic—it was a set of specific habits and tools I started using intentionally, without buying into the hype cycle.

**Tools that actually stayed in my rotation**

I keep a shortlist of AI-assisted tools that I return to, rather than subscribing to every new release. For inline suggestions, I use Copilot, but I treat it as a pair‑programmer rather than a code generator. I write the function signature and a one‑line comment, accept the suggestion, and review it line by line. If I want lighter‑weight completion without the extra context overhead, I switch to Tabnine.

For research and boilerplate, I’ll open Claude and ask it to refactor a function I’ve already written, rather than starting from scratch. The key is that I always own the final decision; the tool provides options, I choose.

**Concrete numbers and steps**

Here’s what changed measurably:

- I stopped manually writing the same five‑line utility functions. Instead, I write the signature and a one‑line comment, accept the suggestion, and review it. That alone shaved about 15 minutes off my average day. Over a month, that’s roughly 60 hours reclaimed, mostly by cutting out the “boilerplate grind.”
- I started using AI to generate test skeletons. I write the assertion logic, and it fills in the setup. My test coverage went from 62% to 78% in three months without extending my workday.
- I use AI for language migration snippets (e.g., converting a Python list comprehension to Rust iterators). I feed it a small, isolated chunk of code, verify the output compiles, and merge it. That cut my migration time by roughly 40% compared to doing it manually.

**The honest limitation**

The trade‑off is context window fatigue. The more context I feed these tools, the more they start sounding like me—which is fine, but sometimes they’ll confidently suggest a pattern that doesn’t exist in my codebase. I’ve learned to keep prompts tight: one function, one clear intent, and always a manual review step before anything lands. If the suggestion feels off, I discard it and try again with a narrower prompt.

**What stays constant**

What I’ve found most useful is treating AI as a force multiplier for the repetitive, well‑defined parts of my workflow, not a replacement for problem‑solving or design work. The productivity gain comes from recovering time I’d otherwise spend on boilerplate, scaffolding, and syntax look‑ups, and redirecting it toward deeper understanding of the systems I’m building.

If you’re starting out, pick one repetitive task—utility functions, test scaffolding, or language migration—and try automating just that. Measure the time saved, adjust your review process, and expand from there. The tools will keep evolving, but the habit of intentional, bounded use is what actually lasts.
