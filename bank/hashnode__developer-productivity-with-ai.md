# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Judgment)

I've been writing software for over a decade, and I've watched a lot of productivity tools come and go. Most of them promised to save me hours and ended up adding another dashboard to check. AI coding assistants are different, but not in the way the marketing suggests. They don't make me 10x faster. They make me roughly 30% faster on the parts of the job that were never the hard part anyway, and that's worth understanding clearly before you build your workflow around them.

Here's what my setup looks like and what I've actually learned from using it daily.

## The Two Tools I Actually Keep Open

I rotate between two assistants depending on the task. For inline completion, GitHub Copilot sits in my editor and handles boilerplate, repetitive patterns, and test scaffolding. For anything requiring reasoning across multiple files or explaining unfamiliar code, I use Claude in a browser tab with the relevant files pasted in.

I stopped trying to find one tool that does everything. Copilot is fast but shallow. It's great when I'm writing a CRUD endpoint and already know the shape of the data. Claude is slower but can hold a longer thread of logic, which matters when I'm untangling a bug in code I didn't write. Trying to force either tool into the other's role wasted about two weeks of my time before I settled on this split.

## Where the Time Actually Goes

The biggest gains aren't where you'd expect. They're not in writing new features faster. They're in the friction tasks that sit between features.

Writing tests is the obvious one. I still design the test cases myself. I decide what edge cases matter, what should be mocked, and what the assertion should actually verify. But once I've written the description of what a test should do, Copilot fills in the implementation about 80% of the time, and I spend 30 seconds reviewing instead of three minutes typing. Over a week, that adds up to a couple of hours.

Documentation is the second. I paste a function into Claude and ask for a docstring in the style of our codebase. I always rewrite the result because it tends to be too verbose and misses the "why," but starting from a draft is faster than starting from nothing.

The third is the one nobody talks about: exploring unfamiliar code. When I join a new repository or need to modify a library I've never touched, pasting 200 lines of code and asking "what does this do, and what's likely to break if I change X" compresses an hour of reading into 15 minutes. This is probably the single highest-value use I've found.

## The Workflow I Actually Use

My process for a typical ticket now looks like this:

1. Read the ticket and write a two-sentence summary of what I think the fix should be. This step is manual and deliberate. It's the point where I make sure I understand the problem.
2. Ask the AI to confirm or challenge my approach. Sometimes it catches that I've misunderstood the data model. Sometimes it confidently agrees with a wrong idea, which is its own kind of useful because it forces me to verify.
3. Write the code with Copilot active. I accept suggestions that match my intent and reject anything that doesn't. I probably accept about 60% of inline suggestions and reject 40%.
4. Write tests with AI assistance, then read every single one before running them.
5. Ask for a review of the diff in plain English. "What does this change do? What might break?" This catches things I miss, not because the AI is smarter, but because a second pass in natural language surfaces assumptions I didn't notice I was making.

The whole thing takes about 45 minutes for a small change that used to take an hour. That's not 10x. It's 25% faster with less mental fatigue, which I'll take.

## Where It Falls Down

Here's the honest part. AI assistants are confidently wrong in ways that are hard to spot.

Last month I asked for a refactor of a payment processing function. The suggestion looked clean, used modern syntax, and passed all my tests. It also introduced a subtle bug where a floating-point comparison that should have been within a tolerance became an exact equality check. The tests didn't catch it because I'd written them to match the suggested behavior. A user reported incorrect totals three days later.

That's the failure mode that matters. Not obvious broken code. Code that looks right, tests right, and is subtly wrong in a way that only manifests under real usage patterns.

My mitigation now is boring but effective: for anything touching money, auth, or data persistence, I write the logic by hand and use AI only for the surrounding scaffolding. The 30% speedup isn't worth a 3 AM incident.

## The Trade-Off I've Accepted

The thing I gave up is the flow state of writing code from scratch. There's a real satisfaction in building something out of nothing, and AI assistance chips away at that. Some days I miss it.

What I gained is capacity. I spend less time on mechanical work and more time on design decisions, talking to users, and reviewing other people's code. Those are the things that actually move projects forward, and they're the things I was always too tired to do well at the end of a long coding session.

## If You're Starting Out

Don't adopt five tools. Pick one inline assistant and one chat-based assistant. Use them for two weeks on real work, not toy projects. Track where they save time and where they waste it. Your numbers will differ from mine because your codebase and coding style are different, and anyone who tells you otherwise is selling something.

The real skill isn't prompt engineering. It's knowing when to stop asking and just write the code yourself. That judgment takes longer to develop than the technical setup, and it's the only part that's genuinely hard to automate.
