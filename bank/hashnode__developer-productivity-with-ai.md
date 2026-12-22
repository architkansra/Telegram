# Developer productivity with AI

# How I Cut My Weekly Coding Hours From 40 to 22 Using AI Tools

I spent years pretending that long hours equaled good work. Then I started tracking where my time actually went, and the numbers were embarrassing. Roughly 60% of my week was not writing code. It was reading code, searching for answers, writing boilerplate, and fighting test failures. So I rebuilt my workflow around AI tooling, measured everything for a month, and the total hours dropped from about 40 to about 22 while output stayed the same or improved. This is the exact setup, what worked, what failed, and the one trade-off I still wrestle with.

## The Audit That Started It

Before touching any AI tool, I logged two weeks of work in a simple spreadsheet. Four columns: timestamp, activity, tool used, outcome. After 14 days, the breakdown was roughly this:

- 31% reading existing code and documentation
- 18% writing boilerplate (CRUD endpoints, DTOs, tests, migration scripts)
- 15% debugging and root-cause analysis
- 12% writing new logic
- 11% code review and PR comments
- 7% meetings and planning
- 6% everything else (config, environment, git housekeeping)

That 60% of non-writing-code time was where the opportunity sat. I did not need AI to write smarter code. I needed it to remove friction from the surrounding work.

## The Stack I Actually Use

I tried a lot of tools and kept five. Here they are with their roles.

**Claude Code** for terminal-based agentic work. This is where most of the time savings came from. I use it for multi-file edits, refactoring passes, and running test suites while I read. A typical task: "Find every place we call the legacy payment service, replace with the new one, update the mocks, run the tests." That used to be a half-day. Now it is about 20 minutes of supervised work.

**Cursor** for in-editor autocomplete and inline edits. The tab completion is good enough that I keep my hands on the keyboard. I use it heavily for DTOs, test cases, and repeating patterns. I do not trust it for anything architectural.

**ChatGPT (web)** for rubber-duck debugging and explaining unfamiliar code. When I inherit a service I did not write, I paste the module and ask it to explain the data flow. Then I ask what could break. The answers are usually 70% right, which is enough to point me in the right direction.

**GitHub Copilot** for PR summaries and commit message generation. Small win, about 10 minutes saved per PR, but it adds up.

**Aider** for quick CLI edits when I do not want to open an editor. Useful for fixing a typo, adjusting a config, or bumping a version across files.

## The Three Workflows That Moved The Needle

### 1. The "Explain Then Modify" Pattern

When I pick up a ticket, I do not start coding. I open the relevant files in Cursor and ask the inline chat to explain the module. Then I ask what would need to change to implement the ticket. I review that plan, edit it, and only then start typing. This sounds like extra steps, but it eliminated a whole class of wrong-direction coding where I would write 200 lines, realize the approach was off, and delete it.

Time saved: roughly 3-4 hours per week.

### 2. Test-First With AI Generation

I write the test description in plain English as a comment, then let Cursor generate the test. I review it, fix the assertions, and run it. It fails (good). Then I write the implementation. This flipped my ratio of tests to implementation time and caught two bugs in one week that I would have missed.

Time saved: about 2 hours per week, plus one production incident avoided.

### 3. The "Find All Callers" Refactor

This is the big one. For any change that touches a shared function, I hand the whole task to Claude Code with a clear instruction and the test command. It searches, edits, runs tests, and reports. I review the diff. The key discipline: I never merge without reading the diff line by line. AI edits are fast and confident, which means they are also fast and wrong in subtle ways.

Time saved: 4-5 hours per week.

## What Did Not Work

I want to be honest about the failures because the marketing for these tools does not mention them.

**AI-generated architecture decisions.** I asked Claude Code to propose a caching strategy for a hot endpoint. It gave me a Redis-based solution that was technically correct and completely wrong for our scale and team. We do not have Redis expertise. The proposal looked polished, which made it dangerous. I now treat AI architecture suggestions as a starting point for a conversation with a human, never as an answer.

**Long autonomous sessions.** If I give an agent a task longer than about 15 minutes of work, quality degrades. It starts hallucinating file paths, repeating edits, and losing track of the original goal. I break everything into chunks under 15 minutes and verify between chunks.

**Trusting generated SQL.** I stopped. The joins were subtly wrong twice in one week. Now I write SQL myself and use AI only to explain query plans.

## The Numbers After One Month

- Weekly hours on the same ticket load: 22 (down from 40)
- PRs merged per week: up from 3-4 to 6-7
- Bugs reported in production from my code: 1 (down from 2-3 per month)
- Time spent in code review of others' PRs: unchanged, and I think this is correct. AI review tools are not there yet for nuanced feedback.

## The Trade-Off I Still Wrestle With

Here is the honest part. I am faster now, but I am also less certain about my own code. When I wrote everything by hand, I knew every line because I had typed it. Now a significant fraction of my shipped code was generated and reviewed, not written. I can read it and understand it, but the muscle memory is thinner. There is a real risk of becoming a reviewer of code I do not fully own.

My mitigation so far: one day a week, I write a feature entirely by hand. No AI. It keeps the skill sharp and reminds me what the tools are actually doing. It also makes the other four days feel noticeably faster, which keeps me honest about the comparison.

## If You Want To Start

Do not buy five tools on day one. Here is the order I would recommend.

1. Start with a free or cheap inline completion tool. Get used to accepting and rejecting suggestions without thinking.
2. Add a terminal agent for refactoring tasks only. Measure before and after on one real task.
3. Add an explanation tool for unfamiliar code.
4. Keep a log for two weeks. The numbers will tell you what to invest in.

The tooling will keep changing. The measurement habit is the part that compounds.
