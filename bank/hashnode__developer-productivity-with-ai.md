# Developer productivity with AI

# How I Actually Use AI to Write Code Faster (And Where It Slows Me Down)

I write production code for a living, and I've wired AI into almost every step of my day. Not as a replacement for thinking — as a way to move faster on the parts that don't need my brain. Here's what stuck.

## 1. Boilerplate I never type anymore

Endpoint scaffolding, DTOs, migration files, config objects. I describe the shape once and generate. What used to be 30–45 minutes of mechanical typing is now 3–5 minutes of review. The catch: I still read every generated line. AI will happily invent a field name that doesn't match my schema.

## 2. Tests as a first pass, not the final answer

I ask for unit tests after writing the function. They're usually about 70% right — wrong edge cases, mocked dependencies that don't exist. I treat them as a checklist of what to verify, then rewrite.
