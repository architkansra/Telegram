# Earning motivation design

# Earning Motivation Design: 5 Visual Patterns I Keep Reusing

I've redesigned earning dashboards for three different products now, and the same handful of visual patterns keep showing up in the ones that actually moved retention. Here's what I reach for, with the specific details that matter.

## 1. The "next milestone" ring, not a progress bar

A linear progress bar reads as "you're behind." A circular ring with the next milestone written inside it reads as "you're almost there." On a recent project I set the ring to fill at 80% before it hits the milestone threshold (say, $50 cashout or 10 tasks), so users see motion even when they're mid-cycle. The number inside is the remaining amount, not the total — "12 more dollars" beats "38 of 50." Retention on day-7 went up modestly; day-30 moved more.

## 2. Two-tier rewards, not one

One reward tier makes people quit after they miss it. Two tiers — a small guaranteed one (every 3 tasks, $0.25) and a larger lottery-style one (every 10 tasks, $2–$5) — keeps the dopamine drip steady while preserving the "maybe this time" pull. I cap the large tier at a fixed budget per user per month so the math doesn't run away.

## 3. Streaks with a grace day, never without

Streaks without a grace day produce churn spikes on day 2 and day 4 — people miss once, lose everything, and don't come back. I always add one "freeze" token per week that the user can spend to protect a streak. It costs almost nothing to implement (a boolean plus a weekly reset) and it's the single highest-impact change I've made to any earning UI.

## 4. Celebration only on earned milestones, never on login

Confetti on login trains people to open the app for the animation, not the work. I reserve celebration (motion, sound, full-screen) for moments where the user actually did something: first cashout, streak milestone, tier unlock. Login gets a quiet, fast load. This sounds obvious but I've inherited codebases where it was backwards, and flipping it alone recovered a chunk of engagement.

## 5. Show the next action, not the dashboard

The home screen's primary CTA should be "Do this next task" with the reward visible, not a summary of earnings. Users who see a number first ask "is that enough?" and leave. Users who see a task first ask "what do I get?" and stay. I keep the earnings total one tap away in a tab, never on the primary screen.

## Tools I actually use for this

- Figma for the ring + celebration micro-animations (Lottie export)
- Mixpanel for cohort retention by milestone hit
- A simple `streak_tokens` table with a weekly cron reset

## The honest limitation

None of this fixes a bad earnings rate. If the underlying pay per task is below what users value their time at, visual motivation just delays churn by a week or two. I've seen a beautifully designed dashboard die because the math under it was insulting. Design is a multiplier on a real value proposition, not a substitute for one. Measure pay-per-minute alongside retention, and if that number is ugly, fix the economics before you fix the pixels.

## Quick checklist before you ship

- [ ] Next milestone is visible above the fold
- [ ] Ring fills past 80% before threshold
- [ ] Grace day exists on any streak
- [ ] Celebration tied to earned action only
- [ ] Primary CTA is "next task," not "your balance"
- [ ] Pay-per-minute tracked as a first-class metric
