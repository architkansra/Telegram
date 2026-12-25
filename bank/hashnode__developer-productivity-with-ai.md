# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I spent six months tracking where my coding hours actually went, comparing a baseline month against months where I deliberately leaned on AI tools. The honest result: I ship roughly 30% more finished work, but only in specific parts of the process. Everywhere else, AI either did nothing or actively slowed me down. This is the breakdown, including the parts that cost me time.

## What I Actually Use

My stack is boring on purpose. I use GitHub Copilot inside VS Code for inline completion, Claude for longer conversations and refactoring plans, and ChatGPT when I want a second opinion on an approach. I tried Cursor for a month and it was fine, but I already had muscle memory in VS Code, and switching editors cost me more than the gains. Pick one inline tool and one chat tool and stop shopping.

## Where AI Earns Its Keep

**Boilerplate and scaffolding.** Generating a CRUD endpoint with validation, a migration, and tests used to take me about 45 minutes. With Copilot filling in the predictable parts, it takes around 20. I still read every line, but the typing is gone. That alone accounts for most of my speedup.

**Tests for existing code.** I paste a function and ask for edge cases I might have missed. About one in three suggestions is genuinely useful, but those are edge cases I would have found only in production. Net win, even with the noise.

**Refactoring mechanical changes.** Renaming across files, converting callback-style to async/await, updating imports after a dependency bump. AI is faster and more accurate than find-and-replace here because it understands intent, not just strings.

**Explaining unfamiliar code.** Dropping a 200-line module into chat and asking "what does this do and what are the failure modes" saves me 15 minutes of reading. I verify the claims, but the map it gives me is right often enough to be worth it.

## Where It Wastes My Time

This is the part most articles skip. AI cost me the most time in three places:

**Unfamiliar libraries.** When I am working with a library I have not used before, Copilot confidently suggests methods that do not exist. I spent an entire afternoon once chasing a hallucinated API before opening the actual docs. For new dependencies, I now write the first few calls by hand from the documentation, then let AI take over once I know the real signatures.

**Complex business logic.** Anything involving domain rules, pricing calculations, or state machines. The suggestions look plausible and compile, but encode wrong assumptions. Reviewing that code took longer than writing it would have, because I had to reverse-engineer what the AI thought it was doing.

**Debugging.** Pasting a stack trace rarely helps. The AI usually suggests the most common cause, which is not the cause. I stopped using it for debugging entirely and went back to logs, bisect, and print statements. Faster.

## My Actual Workflow

I follow four rules that came out of trial and error:

1. **Scope the prompt tightly.** "Add input validation to this function using zod, reject empty strings, return a typed error" works. "Make this better" produces garbage. The more constraints I give, the better the output.
2. **Never commit unreviewed AI code.** I treat generated code like a pull request from a junior developer I have never met. It might be fine. I read it anyway.
3. **Ask for tests first.** When I want AI to write a function, I ask it to write the tests first, then the implementation. This catches hallucinated behavior early and gives me something concrete to verify against.
4. **Keep context small.** One file at a time, with the relevant interfaces pasted in. Dumping the whole repo into context gives worse results, not better.

## The Honest Trade-off

The limitation I have not solved: AI raises my floor but not my ceiling. I am faster at the work I already knew how to do, and no faster at the work I did not. The dangerous part is that it feels like progress even when it is not, because the output is always immediate and polished. I have shipped code that passed review and still was wrong, because neither I nor the reviewer caught the subtle bug the AI introduced.

My fix is mechanical: any code I cannot explain line by line does not go to production. That single rule has saved me more than any tool has.

## What I Would Tell Someone Starting Today

Do not measure success by lines generated or hours saved on scaffolding. Measure it by bugs in production and time spent reviewing. If those two numbers go down, the tools are working. If they go up, you are generating code faster than you can understand it, and that is not productivity. It is a loan against your future self.

Start small. Pick one repetitive task, automate it, measure it for two weeks, then decide whether to expand. That is the whole strategy. Everything else is marketing.
