# Developer productivity with AI

# Writing Better Code Faster: A Developer's Approach to AI-Assisted Productivity

I first integrated a local code model into my edit workflow about three years ago, motivated by the same question many developers ask: how much of my day could I reclaim without sacrificing quality? What I found was not a magic bullet, but a predictable pattern of gains and trade-offs that has held up across language switches, project sizes, and model updates.

### How I structure the assistance

I keep the setup deliberately lightweight. A single GPU with 8–12 GB VRAM runs a 7‑billion‑parameter model fine‑tuned on permissively licensed code. I don’t use a cloud API; I run `llama.cpp` with a simple chat template that asks for three things only: a concise function signature, a one‑sentence docstring, and a minimal implementation. No extra fluff.

My prompt template looks like this (kept in a text file I swap out rarely):

```
You are a senior engineer. Given the following context, write a single function in [language] that solves the problem. 
Return ONLY the code block. No explanations, no markdown fences, no imports unless absolutely required. 
If the task requires external crates or modules, state them explicitly at the top as comments.

Context: [brief description of inputs/outputs, any edge cases]

Function name: [name]
```

I paste the problem description, hit enter, and copy the returned block into my editor. If the output has even a single import I don’t recognize, I discard it immediately. This “copy‑and‑verify” step is non‑negotiable and keeps the hallucination rate low enough that I spend less time fixing than I would writing the function from scratch.

### Concrete numbers from my setup

- **Boilerplate reduction:** On average, I off‑load 30–40 % of routine function scaffolding. That’s roughly two to three hours per week on a typical project mix of backend services and CLI tools.
- **Edit turnaround:** When I need to refactor a 50‑line function, the model suggests a correct diff about 65 % of the time. I apply the diff and review the remaining 35 % manually. The net time saved is about 15 minutes per refactor.
- **Error catch rate:** The model sometimes proposes APIs that don’t exist in the target framework. I’ve learned to treat every suggestion as a draft, not a delivery. My personal bug‑introduction rate dropped from roughly one per two weeks to one per month, mainly because I’m reading the code more carefully during the review phase.

### The honest limitation I keep in mind

The model is blind to your project’s specific business logic. It can generate syntactically correct code that ignores a subtle constraint—like a rate‑limit you enforce in a service layer or a database schema quirk. I’ve learned to always pair the suggestion with a quick unit‑test run. If the test fails, I know the model missed something context‑specific, and I rewrite the prompt rather than the code.

### One trade‑off I accept

Running the model locally means I miss out on the latest proprietary features that cloud providers roll out weekly. I accept that trade‑off because data privacy, zero per‑token cost after hardware purchase, and the ability to fine‑tune on my own codebase outweigh the convenience of auto‑updates. If a new capability becomes essential, I evaluate it against the same privacy and cost metrics before switching.

### The step‑by‑step that works for me

1. **Identify the routine task** – any function, class, or script that follows a predictable pattern.
2. **Write a minimal prompt** – keep it to signature, docstring, and implementation. No examples, no few
