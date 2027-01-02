# Content automation

# I Automated 80% of My Content Workflow — Here's the Exact Stack

I run a small content operation that publishes across three blogs, a newsletter, and two social channels. For the first two years I did everything by hand. It nearly broke me. Now about 80% of the pipeline runs without me touching it, and the remaining 20% is the part that actually matters — ideas, editing, and judgment.

Here's the exact stack and the order I built it in.

## Step 1: A Single Source of Truth for Ideas

Every idea starts in one Notion database. Columns: idea, working title, target keyword, funnel stage, status, and a "why now" note. That last column is critical. If I can't write one sentence explaining why this piece matters right now, it doesn't get written. This single filter cut my wasted drafts by roughly half.

I triage this database once a week. Ideas older than 90 days get archived. Ideas with a strong "why now" get promoted to the writing queue.

## Step 2: The First Draft Engine

I write first drafts myself for anything strategic. For listicles, comparisons, and how-to posts, I use a templated prompt in Claude with three inputs: the working title, three bullet points of what I know, and the tone I want. The output is never publishable. It's a skeleton that saves me about 90 minutes per piece because I'm no longer staring at a blank page.

The key detail: I paste in my own examples of past writing so the model mimics my structure, not its default voice. Without that step the drafts sound like every other AI article on the internet.

## Step 3: Editorial Workflow in ClickUp

Each piece moves through five statuses: Draft, First Edit, Fact Check, Final Polish, Scheduled. I use ClickUp automations to assign the right person at each stage and ping Slack when something sits in a status for more than 48 hours. That 48-hour rule is what keeps things from rotting in review.

## Step 4: Publishing Automation

This is where the real time savings live. I use Make (formerly Integromat) with these scenarios:

- When a ClickUp task moves to "Scheduled," Make pulls the final markdown from Google Docs and pushes it to WordPress as a draft.
- A second scenario pulls the meta description, featured image, and category from custom fields and fills them in.
- A third scenario schedules the post for a specific time and cross-posts a truncated version to LinkedIn and a thread-ready summary to a Notion page for manual Twitter posting.

Total setup time was about six hours. It saves me roughly four hours per week now.

## Step 5: Distribution and Repurposing

Each published post triggers a Make scenario that:

- Generates three short-form snippets using a template prompt
- Drops them into a Buffer queue
- Adds the post to an email sequence in ConvertKit with a 14-day delay

The delay matters. I tried same-day email sends and open rates were noticeably lower. A two-week gap between publication and email notification consistently performs better in my audience.

## The Honest Limitation

Automation handles the plumbing beautifully. It does not handle taste. My best-performing pieces are still the ones I wrote entirely by hand, with no AI in the process. The automated pipeline produces competent, useful content. It does not produce work that makes someone email me to say "this changed how I think." I've accepted that trade-off: volume and consistency from the machine, insight and voice from me. The system fails if I let the ratio invert.# I Automated 80% of My Content Pipeline — Here's the Exact Stack

I run a small content operation across three blogs, a newsletter, and two social channels. For the first two years I did everything by hand. It nearly broke me. Now roughly 80% of the pipeline runs without me touching it, and the remaining 20% is the part that actually matters: ideas, editing, and judgment.

Here's the exact stack and the order I built it in.

## Step 1: A Single Source of Truth for Ideas

Every idea lives in one Notion database. Columns: idea, working title, target keyword, funnel stage, status, and a "why now" note. That last column is the gatekeeper. If I can't write one sentence explaining why a piece matters, it doesn't get written. This single filter cut my wasted drafts by roughly half.

I triage the database once a week. Ideas older than 90 days get archived. Ideas with a strong "why now" get promoted to the writing queue.

## Step 2: The First Draft Engine

I write first drafts by hand for anything strategic. For listicles, comparisons, and how-to posts, I use a templated prompt in Claude with three inputs: the working title, three bullet points of what I know, and the tone I want. The output is never publishable. It's a skeleton that saves me about 90 minutes per piece because I'm no longer staring at a blank page.

The critical detail: I paste in my own examples of past writing so the model mimics my structure, not its default voice. Without that step the drafts sound like every other AI article on the internet.

## Step 3: Editorial Workflow in ClickUp

Each piece moves through five statuses: Draft, First Edit, Fact Check, Final Polish, Scheduled. I use ClickUp automations to assign the right person at each stage and ping Slack when something sits in a status for more than 48 hours. That 48-hour rule is what keeps things from rotting in review.

## Step 4: Publishing Automation

This is where the real time savings live. I use Make with these scenarios:

- When a ClickUp task
