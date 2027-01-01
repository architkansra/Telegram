# AI workflows

# A Timeless Framework for AI-Enhanced Workflows

I’ve learned that the difference between a one-off experiment and a repeatable system comes down to structure, not the model itself. Over years of integrating language models into daily production tasks, I’ve settled on a framework that doesn’t care which model is running behind the scenes—it works the same whether the engine is updated next month or three years from now.

### The Four Anchors of a Durable Workflow

1. **Objective-first documentation**  
   Before I open any interface, I write the goal in plain language, including the desired output format, tone, and non-negotiable constraints. This document becomes the single source of truth for every prompt variation I generate later. If the goal shifts, I update this text first; the rest of the pipeline stays untouched.

2. **Prompt skeleton with pluggable variables**  
   I use a consistent skeleton: role, context, task, format, constraints. The variables—the "what" and "how much"—change per project, but the skeleton never does. This means I can swap models, adjust temperature, or adjust token limits without re‑inventing the prompt from scratch.

3. **Output validation layer**  
   Every run passes through a quick check against a predefined checklist: Does the response match the requested format? Are all required sections present? Is the tone appropriate? I usually do this with a simple script or a secondary, lighter model call. If it fails, the workflow loops back to the prompt skeleton with a specific error note, not a vague “try again.”

4. **Export and hand‑off protocol**  
   The final step is always the same: output is exported to a agreed‑upon format (markdown, CSV, JSON, etc.) and placed in a designated folder with a naming convention that includes the project tag and a version identifier. This makes archiving and later retrieval straightforward, regardless of how many iterations have occurred.

### Concrete Numbers and Tools That Have Stayed Useful

- **Token budgeting:** I keep the core prompt under 300 tokens when possible, reserving the rest for context. This keeps costs predictable and response times consistent.
- **Temperature setting:** 0.2 for deterministic tasks (extraction, formatting), 0.7 for creative drafting. I never change this mid‑workflow; it’s part of the skeleton.
- **Checklist length:** Typically 5 to 7 items. Any more and the validation step becomes noisy; any fewer and quality slips go unnoticed.

### One Honest Limitation

The framework is rigid by design, which means it doesn’t adapt well to projects that require heavy, unstructured exploration. If a task’s objectives shift daily or its output format changes frequently, the skeleton needs a substantial rewrite rather than a simple variable swap. I treat that as a signal to either adjust the workflow’s scope or fall back to a more flexible, ad‑hoc approach for that specific project.

### Why This Endures

Because every step is documented in plain text, version‑controlled, and free of model‑specific syntax, I can revisit a workflow from two years ago and run it through a new model with zero adjustments. The value isn’t in the model—it’s in the repeatable structure that sits between the user and the model.
