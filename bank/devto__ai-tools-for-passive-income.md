# AI tools for passive income

# Building a $300/Month Micro-SaaS with AI Coding Assistants: What Actually Worked

I didn't set out to build a passive income stream. I set out to solve a specific annoyance: manually converting JSON to TypeScript interfaces every time I integrated a new API. That annoyance became a weekend project. The weekend project became a tool I used daily. Six months later, it pays for my coffee habit and occasional server costs.

Here's the honest breakdown of what I built, which AI tools actually saved time versus which ones created more work, and the one trade-off I still navigate.

## The Product: json2ts.com

A dead-simple web app. Paste JSON, get TypeScript interfaces. Handles nested objects, arrays, optional fields, unions for mixed-type arrays. No auth, no database, no user accounts. Deployed on Vercel's free tier. Costs me $0/month to run.

Revenue: ~$300/month from a single Carbon Ads placement and a "buy me a coffee" link that surprisingly converts at 0.8% of unique visitors.

Traffic: 45k unique visitors/month, almost entirely organic search for "json to typescript converter" and long-tail variations.

## The Stack That Worked

**Cursor** — This was the genuine accelerator. Not Copilot, not ChatGPT in the browser. Cursor's composer mode let me describe the entire transformation logic in one prompt and get a working AST-based parser in ~20 minutes. The key was feeding it the TypeScript compiler API documentation as context. Without that, it hallucinated deprecated APIs.

**Vercel + Next.js 14 (App Router)** — Zero config deployment. Edge functions for the conversion endpoint mean sub-100ms response times globally. The free tier handles my traffic with room to spare.

**Tailwind CSS + shadcn/ui** — I'm not a designer. shadcn gave me accessible, copy-pasteable components that look professional without design decisions on my part.

**Plausible Analytics** — $9/month. Privacy-friendly, no cookie banner needed, and I can see exactly which search terms drive conversions.

## The AI Workflow That Actually Saved Time

**1. Specification first, code second.** I wrote a 200-line SPEC.md before touching Cursor. Edge cases: circular references, 50MB input limits, handling `null` vs `undefined`, union type generation for heterogeneous arrays. Cursor implemented the spec faithfully because the requirements were unambiguous.

**2. Test-driven prompting.** I pasted 50 real-world JSON samples into a test file first. Then prompted: "Write a parser that passes all tests in tests/fixtures/*.json." Cursor's first pass failed 12 tests. I pasted the failures back, it fixed 10. Two more iterations got 100% pass rate. Total time: 45 minutes.

**3. Incremental refactoring, not big bangs.** When I needed to add JSDoc comment generation, I didn't ask for the whole feature. I asked: "Add a `generateJSDoc` function that takes a TSType node and returns a string. Here's the existing AST visitor pattern." Small, scoped tasks = fewer hallucinations.

**4. Documentation as context.** The TypeScript compiler API is poorly documented. I downloaded the official docs as markdown, dropped them in a `/docs` folder, and referenced `@docs/typescript-compiler-api.md` in prompts. This alone prevented ~80% of the API hallucinations I'd seen in earlier experiments.

## Where AI Created More Work

**UI polish.** Cursor is terrible at "make it look good." It generates Tailwind classes that technically work but feel off — inconsistent spacing, weird hover states, mobile breakpoints that break at 320px. I spent 3x longer fixing AI-generated UI than writing it myself from shadcn components.

**SEO content.** I tried having Claude write the landing page copy targeting "json to typescript converter." It produced grammatically perfect, conversion-free marketing fluff. I rewrote it myself in 30 minutes: clear headline, live demo above the fold, one-sentence value prop, social proof (GitHub stars). The human version converts at 2.3%; the AI version was at 0.4%.

**Error handling edge cases.** The AI consistently missed: malformed JSON that crashes the parser, 50MB payloads that timeout edge functions, recursive structures that blow the call stack. I had to write defensive code manually. The AI's happy-path bias is real.

## The Honest Trade-Off

**Zero moat.** Anyone with Cursor and a weekend can clone this. The parser logic isn't proprietary — it's a thin wrapper around the TypeScript compiler API. My defensibility is entirely SEO position and the compounding effect of 18 months of content updates (adding React PropTypes output, Zod schema generation, Python dataclasses).

If Google's algorithm shifts or a better-funded competitor enters, revenue drops to near zero overnight. I accept this because the maintenance burden is ~2 hours/month. But I don't kid myself that this is a "business" in any durable sense. It's a cash-flowing asset with an expiration date I can't predict.

## Numbers That Matter

| Metric | Value |
|--------|-------|
| Build time (initial) | 14 hours over 3 weekends |
| Monthly maintenance | 2 hours |
| Server costs | $0 (Vercel free tier) |
| Analytics | $9/month (Plausible) |
| Domain | $12/year |
| Monthly revenue | $280–$320 |
| Profit margin | ~96% |
| Churn risk | 100% dependent on Google traffic |

## What I'd Do Differently

**Start with distribution, not code.** I got lucky with SEO. If I rebuilt, I'd spend week one writing 10 technical articles targeting long-tail keywords ("convert json to zod schema," "typescript interfaces from api response") and submitting to relevant newsletters/Reddit communities. Code is the easy part; traffic is the constraint.

**Charge from day one.** Even $3/month for "pro" features (batch conversion, API access, custom type mappings) would've validated willingness to pay. The donation model leaves money on the table and creates zero switching costs.

**Build an email capture.** 45k monthly visitors, zero email addresses collected. That's 500k+ missed touchpoints annually. A simple "get notified when we add Python/Rust/Go output" form would compound.

## The Real Passive Income Insight

The "passive" part only exists because I built something **boring** that solves a **repetitive, well-defined problem** for developers who **search for solutions**. AI accelerated the build by ~60%, but it didn't find the opportunity
