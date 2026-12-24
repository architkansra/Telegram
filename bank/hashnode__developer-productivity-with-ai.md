# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Control)

I have been writing production software for about eight years. For the last two, AI assistants have sat open in a tab next to my editor every single working day. My velocity went up. My stress went down. But not in the way the demos suggest, and not without a few ugly mistakes I had to clean up. This is the honest version of what changed, what stayed the same, and where I still do not trust the machine.

## What AI Is Actually Good For

The biggest productivity win was never the headline feature. It was not "write my app for me." It was the death of the blank file.

Before AI, I lost fifteen to thirty minutes per task just getting to the first line of meaningful code. Boilerplate. Imports. Test scaffolding. A quick regex to parse a log line. The kind of work that is not hard, just tedious, and that quietly drains the energy I need for the actual problem.

Now I describe the shape of what I want in one or two sentences and get a starting point I can edit. My honest estimate is that this saves me roughly forty minutes per day on a normal workday. That is not a doubling of output. It is a real, compounding reduction in friction.

The second win is reading code I did not write. When I inherit a legacy module with no documentation, I paste the function into an assistant and ask: "What does this do, what are the edge cases, and what would break if I changed line 42?" I still verify everything. But the first pass takes minutes instead of an hour.

## The Workflow That Stuck

I tried several setups and settled on one that fits how I think. I use a code-aware editor with inline completion enabled, plus a chat panel on the side. Two tools, not five. Every additional tool I added became context-switching overhead that ate the time it was supposed to save.

My actual loop looks like this:

1. I write a one-paragraph spec in a comment at the top of the file. Inputs, outputs, constraints, what must not happen. This takes two minutes and is the single highest-leverage thing I do.
2. I ask the assistant to generate the function signature and skeleton. I review the signature carefully because a wrong type propagates everywhere.
3. I fill in the logic myself or accept small generated blocks, never large ones. My rule: I never accept a generation longer than about twenty lines without reading it line by line. If I cannot explain it to a junior developer, I rewrite it.
4. I write the tests myself. This is non-negotiable. The assistant can draft test cases, but I decide what "correct" means. AI writes tests that pass the generated code, which defeats the purpose.
5. I run the full suite locally before any pull request. Every time. No exceptions.

## Where It Breaks Down

Hallucinated APIs are the most dangerous failure mode. The assistant confidently suggests a method on a library that does not exist, or a flag that was removed three versions ago. I have been burned twice by this in production code. Now I verify every external call against the actual documentation, even when it looks right.

Security is the second risk. I caught an assistant suggesting I store an API key in a client-side environment variable that was exposed in the browser bundle. It was not malicious. It was just wrong, and it was wrong in a way that would have leaked credentials. I now treat any security-adjacent generation with the same suspicion I would treat code from a stranger.

The third limitation is taste. AI is excellent at the average solution and mediocre at the right one. It will suggest a generic retry loop when what I need is a circuit breaker. It will write a god function when what I need is three small ones with clear boundaries. The code it produces usually works. It rarely composes well with the rest of my system. That is the part I still do myself.

## Numbers From My Last Quarter

I track this loosely, not with a spreadsheet. But roughly:

- Time from ticket to first working branch: down about 35 percent.
- Time spent on boilerplate and scaffolding: down about 70 percent.
- Time spent on debugging: roughly unchanged. AI helps me read stack traces faster, but it also introduces bugs I would not have written myself, so it nets out.
- Pull request review comments from my teammates: slightly up. They catch things I glossed over. That is a healthy signal, not a failure.

## The Honest Trade-Off

The real cost is cognitive. When I lean on generation too heavily, my typing slows down not because my fingers are slower but because my thinking is. I stop holding the whole system in my head. I have had days where I shipped more lines than ever and understood the system less than ever. That is a bad deal.

So my rule now is simple: AI accelerates the parts of my work that are not the thinking. It does not do the thinking. The moment I notice myself accepting code I have not fully read, I close the chat panel and write the next fifty lines by hand. That reset takes ten minutes and saves hours of confusion later.

## If You Are Starting Today

Pick one tool and learn it deeply instead of chasing every new release. Write the spec comment before you generate anything. Keep AI output small and reviewable. Write your own tests. Verify every external API call against real documentation. And protect the parts of your work that build understanding, because that understanding is the actual asset. The code is replaceable. The mental model is not.

If you do those things, the productivity gains are real and they compound. If you skip them, you ship faster for about a month, and then you spend the next three fixing things you do not understand. I have done both. The first path is the one worth staying on.
