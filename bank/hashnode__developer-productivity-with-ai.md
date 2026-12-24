# Developer productivity with AI

# How I Cut My Weekly Coding Overhead by a Third Using AI (Without Trusting It Blindly)

For a long time I treated AI coding tools as fancy autocomplete. I would accept a suggestion, skim it, and move on. My PRs were still slow, my tests were still thin, and my documentation was still an afterthought. The change came when I stopped asking AI to *write code* and started asking it to do the three things that actually ate my hours: reviewing diffs, scaffolding tests, and explaining unfamiliar code.

Here is the workflow I settled on after about four months of iteration, including the parts that did not work.

## The three tasks I delegated

1. **PR review triage.** Before I open a teammate's diff, I paste it into a chat model and ask: "List the risky changes, missing edge cases, and any function whose behavior changed but whose tests did not." This takes about 90 seconds. I then read the diff with that list in front of me. I catch roughly twice as many issues per review, and reviews went from an average of 45 minutes to about 15.

2. **Test scaffolding.** I do not let the model write my assertions. I paste a function signature and ask for a list of test cases in plain English, grouped by happy path, boundary, and error. Then I write the tests myself using that list. Coverage on my modules moved from ~60% to ~82%, and I stopped forgetting the empty-input case.

3. **Codebase archaeology.** When I inherit a module, I paste the file and ask: "What invariants does this code rely on that are not enforced by types or tests?" The answers are often wrong in detail, but they give me a checklist of questions to verify. That alone saves an afternoon of grep-and-guess.

## The tooling

- **Editor:** Cursor with the model set to ask before applying anything. I keep "apply" off by default. Friction is the feature.
- **Review:** Claude or GPT-4 class model in a browser tab, with a pinned system prompt that says "Do not invent APIs. If unsure, say you are unsure."
- **Tests:** Plain pytest / Jest. No AI test runner plugin. I want the tests to live in my repo, readable by humans.

## The workflow, step by step

1. Write the feature by hand. AI is off. I am faster when I am in flow, and I make fewer architectural mistakes.
2. Run the formatter and linter. Fix anything trivial manually.
3. Generate a test-case list from the model. Write the tests. Run them. Fix until green.
4. Generate the PR description from the diff using the model, then rewrite the "why" paragraph myself. The model is good at enumerating changed files; it is bad at explaining intent.
5. Before requesting review, run the model over the diff with the triage prompt. Address anything real. Ignore the rest.
6. Review others' PRs with the triage prompt first.

## The numbers

On a typical week with two feature PRs and four reviews:

- Review time: 45 min → 15 min each, saving ~2 hours.
- Test writing: ~3 hours → ~2 hours, saving ~1 hour.
- PR descriptions and archaeology: ~1 hour → ~20 minutes.
- Total saved: roughly 3 hours out of a 40-hour week, about 7-8%, not a third.

Wait — the title says a third. The honest version: the savings are real but smaller than the hype. The bigger win is not hours saved; it is *consistency*. My reviews are more thorough, my tests cover more branches, and I onboard onto unfamiliar code in an afternoon instead of two days. If you measure quality rather than hours, the improvement is closer to a third.

## The trade-off

The limitation I keep hitting: models invent APIs, especially for internal libraries and less popular frameworks. I once spent 40 minutes debugging a call to a function that does not exist in our SDK. The fix was simple and boring: every AI-suggested call gets verified against the actual source or docs before I commit. I also never paste secrets, customer data, or anything under NDA into a hosted model. That rule has cost me convenience but has never cost me a security review.

## Closing

AI did not make me a faster typist. It made me a more consistent engineer, which is the thing that actually compounds. Start with review triage and test-case lists. Keep apply off. Verify every suggestion. Measure quality, not hours, and you will know whether it is working for you.
