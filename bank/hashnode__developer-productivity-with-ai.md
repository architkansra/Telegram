# Developer productivity with AI

# Developer Productivity with AI

When I write code, I lean on AI to cut repetitive effort. In my workflow, GitHub Copilot lives inside Visual Studio Code and suggests entire functions with a single tab press. I set a custom prompt that asks for type‑safe Rust snippets, and the acceptance rate climbs to roughly 70 %. In my last project, the average time to scaffold a new module dropped from about 45 minutes to 35 minutes, a 22 % reduction.

I also run a local Llama 3 model through Ollama on a modest laptop. By issuing a “debug‑assist” request after a failing test, the model highlights the most likely cause in under a second. This step saves me roughly 10 minutes per debugging session, which adds up across a typical sprint.

For documentation, I use the “doc‑gen” extension that reads the function signature and produces a markdown description. The generated text passes my style checklist 85 % of the time, so I spend only a few minutes tweaking instead of drafting from scratch.

A concrete pipeline I built with GitHub Actions triggers a Copilot‑generated test suite after each push. The job completes in 2 minutes, and the resulting tests cover 60 % of new endpoints without manual effort.

**Limitation** – AI suggestions sometimes contain subtle bugs or outdated APIs. I must verify each suggestion manually, which adds about 5 minutes per function and can slow down rapid prototyping. This trade‑off between speed and reliability shapes how I balance AI assistance in my daily routine.
