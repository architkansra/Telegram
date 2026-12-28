# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Works After 18 Months

I started offering "AI-assisted development" as a line item on proposals about eighteen months ago. Not because I had a grand strategy, but because a client asked if I could deliver a migration twice as fast. I said yes, then spent three weekends figuring out how to not embarrass myself. Here's what survived.

## The short version

AI agents are good at the boring 60% of a freelance project. They are bad at the 20% that clients actually pay premium rates for. If you price and scope around that split, you can take on more work without burning out. If you pretend the split doesn't exist, you will deliver slop and lose a client.

## Where agents actually save me time

I use a combination of a coding assistant with agent mode, a terminal-based agent for refactors, and a separate tool for generating tests. I'm deliberately not naming them because the landscape rotates every quarter and you should pick whatever your editor supports natively.

Concrete wins:

- **Scaffolding migrations.** Moving 40 React components from one styling approach to another. Agent does the mechanical find-and-replace, I review the diff. Four hours of work becomes ninety minutes.
- **Test generation for pure functions.** Give it the function, ask for edge cases, review. Saves roughly 30% of test-writing time. The generated tests are shallow, but they catch regressions, which is the point.
- **Boilerplate for integrations.** Stripe webhook handlers, OAuth callbacks, CRUD endpoints. The agent knows the patterns. I still rewrite the error handling because agents default to "log and continue," which is wrong for money paths.
- **Documentation drafts.** First pass of a README from the codebase. I rewrite the "why" sections. Saves about an hour per project.

## Where I stopped using them

This is the list that cost me the most tuition:

- **Architecture decisions.** An agent will confidently propose a microservice split for a 200-user app. The first time I followed that advice, the client paid for infrastructure they didn't need for two years.
- **Security-sensitive code.** Auth flows, permission checks, anything touching user data. I write these by hand and review with a checklist. Agents miss subtle authorization bugs because they optimize for "works in the happy path."
- **Anything where the client's business logic has edge cases they haven't documented.** Agents fill gaps with plausible fiction. I once shipped a pricing calculation that rounded differently than the client's accounting system. Three weeks of reconciliation.
- **Final code review.** I read every diff. Not skimming. Reading. If I can't explain a line to the client on a call, it doesn't ship.

## Pricing

I used to charge hourly. I stopped. AI agents make hourly billing adversarial — the faster I get, the less I earn, and the incentive to use agents is to reduce my own income.

I moved to fixed-price per deliverable, scoped in writing. The scope document lists: what ships, what doesn't, what counts as a change request. The agent time is invisible to the client. They pay for the outcome, the judgment, and the accountability.

A typical small project: a landing page with a contact form, basic CMS, and deployment. Fixed price, two-week delivery, one revision round included. Before agents, I quoted three weeks. The difference is margin, not speed — I use the freed time for review and for taking another project.

## The client conversation

I do not hide that I use AI. I also do not lead with it. When asked, I say something like: "I use AI tools for scaffolding and repetitive work, the same way I use a linter or a framework. Every line is reviewed before it ships, and I'm accountable for the result." That sentence has never lost me a client. Leading with "I can do it 5x faster with AI" has.

The reason: clients don't buy speed. They buy "this will work and someone will fix it if it doesn't." Your job as a freelancer is to be that someone. The agent cannot be accountable. You can.

## Quality control routine

Every project follows the same loop, no exceptions:

1. Agent generates a first pass.
2. I read the diff in full, in my editor, not in a chat window.
3. I run the test suite. If coverage dropped, I add tests before continuing.
4. I run a linter and a type checker with strict settings.
5. I deploy to a staging environment and click through the flows manually.
6. I write a short changelog entry in my own words explaining what changed and why.

Step six is the one most people skip. It forces me to understand what the agent did. If I can't write the changelog entry, I don't understand the change, and that's a stop signal.

## The honest trade-off

The honest trade-off is this: AI agents raise the floor and lower the ceiling of your work, at least in the short term. The floor rises because the boring parts get done faster and more consistently. The ceiling lowers because it's easier to ship code you don't fully understand, and that debt compounds quietly until a client calls you at 11pm about a bug you can't reproduce.

The way out is discipline, not a better model. Read the diffs. Write the changelogs. Scope in writing. Price the outcome, not the hours. The agents are a tool. The accountability is still yours. That hasn't changed, and I don't think it will.
