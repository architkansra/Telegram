# Developer productivity with AI

# How AI Actually Changed My Coding Workflow (and the Parts I Still Don't Trust It With)

I've been writing software for over a decade, and for most of that time my productivity gains came from the boring stuff: better editor shortcuts, a faster test runner, a second monitor. AI tools didn't replace any of that — they sat on top of it. But after roughly a year of daily use, my throughput on certain task types genuinely doubled, while on others nothing changed at all. This post is about telling those apart.

## What changed first: the shape of my day

Before AI, a typical feature took me through a predictable cycle: read the spec, sketch an approach, write the implementation, write tests, debug, refactor for review. The ratio was roughly 30% reading and thinking, 40% typing, 30% debugging.

After integrating AI into the loop, the typing share dropped to about 15%, and the reading/thinking share climbed to nearly 60%. That sounds like less work, but it isn't — it's *different* work. I spend more time evaluating whether a generated block is correct than I used to spend writing it. The bottleneck moved from my fingers to my judgment.

## Where it genuinely helps

**Boilerplate and scaffolding.** When I need a new API route with validation, error handling, and a matching test file, I describe it in a comment and get a working skeleton in seconds. Not perfect — usually the error codes are wrong and the validation library isn't the one my team uses — but the structure saves me 10-15 minutes per endpoint. On a project with 40 endpoints, that's a real number.

**Test generation for existing code.** I'll paste a function and ask for edge cases. The model reliably proposes the obvious ones (null, empty, boundary values) and occasionally a non-obvious one I'd have missed. I estimate this catches about one in five bugs before they reach review. The tests still need editing — the assertions are sometimes backwards, and mocks are usually hallucinated — but they're a scaffold, not a deliverable.

**Refactoring with a clear target.** "Convert this class to use dependency injection instead of singletons" or "extract this inline SQL into a repository method." When the instruction is precise and the scope is bounded, the results are good. Vague instructions like "clean this up" produce noise.

**Rubber-ducking with code.** I'll paste a confusing error and ask what could cause it. Even when the answer is wrong, the list of hypotheses gives me a search path I wouldn't have had. This alone has cut my "stuck" time noticeably.

## Where it doesn't help (and where I stopped trying)

**Novel architecture.** If the decision involves trade-offs between services, data flow, or team conventions, AI suggestions are confidently generic. They don't know my latency budget, my on-call rotation, or that we deprecated that library last quarter. I stopped asking for architectural advice and now only ask for implementations of decisions I've already made.

**Debugging non-local failures.** Distributed systems bugs — race conditions, partial failures, timeout cascades — require reasoning about state I haven't described well enough. The model confidently attributes causes to things that aren't causes. I now treat its debugging hypotheses as a starting point for my own investigation, never as a conclusion.

**Security-sensitive code.** Auth flows, crypto, input sanitization. The failure mode here isn't "wrong answer" — it's "looks right, passes tests, has a subtle hole." I write these by hand and review them twice. The time I save elsewhere buys me the attention for this.

## My actual workflow, concretely

1. I write the function signature and a comment describing intent *before* touching AI. This forces me to think.
2. I ask for an implementation, then immediately diff it against what I'd have written. The differences are where I learn.
3. I run the tests. If they pass on the first try, I'm suspicious, not relieved.
4. I rewrite anything I don't fully understand, even if it works. Especially if it works.
5. Before submitting a PR, I re-read every line as if I wrote it from scratch. I frequently find logic I can't justify, and that's the signal to rewrite it.

## The honest trade-off

Here's the limitation I promised: AI makes me faster at producing code and slower at trusting it. My review load — on my own work — has roughly doubled. I catch more bugs than before, but I also generate more code that needs catching. The net effect on quality is positive, I think, but only because I invested the saved typing time into stricter review. If I'd banked that time as throughput, quality would have dropped.

There's also a subtler cost: I'm less fluent in the APIs I use daily. When I let the model write the fetch call, I stop remembering the option names. That's fine for code I touch once. It's dangerous for code I'll maintain for years. My compromise is to hand-write anything I'll be the on-call for.

## Where I'd start if I were beginning today

Pick one repetitive task — writing tests, writing migration scripts, generating mock data — and automate only that for a month. Measure before and after honestly. Then expand. Don't adopt everything at once; the failure mode isn't that AI is useless, it's that you stop thinking and can't tell the difference between the two.
