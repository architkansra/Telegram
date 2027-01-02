# Developer productivity with AI

# How I Actually Use AI to Ship More Code (Without Shipping More Bugs)

I have been writing software for a living for over a decade, and for the last two years AI tools have sat inside my editor every single day. This is not a hype piece. It is the exact workflow I settled on after burning through three tools, two cancelled subscriptions, and one very embarrassing production incident.

## The stack I landed on

I tried running everything through a single assistant. That failed. Different jobs need different strengths, so I split the work:

- **GitHub Copilot** for inline completion while typing. It is fast, low-friction, and rarely wrong on syntax.
- **Claude (via chat)** for reasoning-heavy tasks: refactoring a module, writing a migration plan, explaining unfamiliar code.
- **Cursor** when I need edits across several files at once, because its multi-file context actually holds together.

I keep Copilot on autocomplete only. I disable its chat panel. The chat is where I lose twenty minutes arguing with a confident wrong answer.

## Where AI genuinely pays off

**Boilerplate and glue.** A new Express route with validation, error handling, and a Zod schema used to take me fifteen minutes. With completion, I type the signature and tab through. About four minutes now, and I still read every line.

**Test scaffolding.** I paste a function and ask for test cases covering edge inputs. I never merge these untouched. Roughly one in three tests has an assertion that asserts the wrong thing with great confidence. I treat AI tests as a checklist of scenarios, not finished tests.

**Explaining legacy code.** When I inherit a module nobody documented, I paste it and ask for a plain-English summary plus a list of side effects. This is the single highest-value use. It compresses hours of reading into minutes.

**Drafting commit messages and PR descriptions.** Small, but it compounds. My PR descriptions used to be one line. Now they have context, which makes review faster for everyone.

## Where I refuse to use it

**Architecture decisions.** AI will happily propose a microservices split for a CRUD app. I decide boundaries myself.

**Security-sensitive code.** Auth flows, crypto, anything touching user data. I write it by hand and have a human review it. Full stop.

**Anything I cannot verify quickly.** If checking the output takes longer than writing it, the tool is not helping. This sounds obvious. It took me months to internalize.

## My review rule

Every line an AI writes gets treated as if a junior developer wrote it on their first week. I read it, I run it, I test the edge cases. The tool is a draft generator, not a colleague.

A number that keeps me honest: my PR review time did not drop when I adopted AI. It stayed flat. What dropped was the time spent typing. The review discipline is the price. Skip it and you ship bugs faster, which is worse than shipping slowly.

## The one honest limitation

AI assistants are trained to be helpful, which means they are trained to produce *an answer*, not *no answer*. When the correct response is "I don't know" or "this design is flawed," you still get a plausible-looking block of code. That plausibility is the trap. The output is not a proposal you evaluate; it arrives pre-formatted and confident, and confidence is persuasive even when it is wrong.

My fix is mechanical: before accepting any non-trivial block, I ask myself one question — *would I have written this if no assistant existed?* If the answer is no, I stop and think. That five-second pause has saved me more than any prompt engineering trick.

## Closing thought

AI did not make me a better programmer. It made me faster at the parts of programming I already knew how to do. The thinking still has to come from somewhere, and that somewhere is still me. Tools change. That part does not.
