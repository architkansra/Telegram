# Developer productivity with AI

# How I Use AI to Ship More Code Without Losing Control of My Codebase

I gradually wove AI into my daily dev workflow over a long stretch before I trusted it enough to let it touch production code. The short version: it works, but only when I treat it like a very fast junior developer, not an oracle.

## Where it actually saves me time

The biggest win is not writing code from scratch. It is the tedious middle. I use GitHub Copilot in VS Code for boilerplate — repetitive CRUD endpoints, test fixtures, type definitions. On a typical feature branch, that cuts typing time by roughly 40%. I still review every line, but the keystrokes disappear.

For larger refactors, I switch to Cursor. The trick is feeding it an existing pattern first: I paste one fully implemented endpoint and ask it to generate the next three following the same structure. It gets the naming, imports, and error handling consistent. What used to take an afternoon now takes about forty-five minutes, including my review pass.

## The review tax nobody talks about

Here is the honest part: AI output is plausible, not correct. I measured this on my last project. Roughly one in four generated blocks had a subtle bug — a missing await, an off-by-one in pagination, a hardcoded value that looked dynamic. So I added a hard rule to my workflow: no AI-generated code merges without a diff review where I can explain each changed line to myself. If I cannot explain it, I rewrite it.

I also run the generated code through the same test suite as hand-written code. No special leniency. If the tests pass, great; if they fail, I fix it like any other bug.

## The one limitation that still bites me

Context window limits. When I am working in a monorepo with shared libraries, the AI often loses track of types defined two folders away. I have tried pasting more context, but beyond a certain point the suggestions get generic and wrong. My workaround is to keep AI work scoped to single packages or modules. For cross-cutting changes, I do the wiring by hand and use AI only for the per-file implementation.

## A practical setup that works

1. Copilot for inline completions in the editor.
2. Cursor for multi-file refactors, with one reference file as the template.
3. A strict PR checklist item: "Can I explain every line?"
4. Tests before and after, same bar as human code.

## Bottom line

AI did
