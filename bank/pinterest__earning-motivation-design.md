# Earning motivation design

# Designing Earning Motivation: What Actually Moves People to Pay

I have designed earning-motivation surfaces for more than forty small products, from creator payout dashboards to reward-based learning apps. The pattern that repeats: people do not quit because rewards are small; they quit because the path to the first reward feels invisible. My job is to make progress legible in under three seconds.

## The One Metric I Design Around

I optimize for "time to first visible earning." Not revenue, not sign-ups. If a new user cannot see a number that will grow, they leave before value compounds.

My working target is a first visible increment within the first interaction. That means:

- A counter on screen before any onboarding copy
- A progress ring that starts at 0%, not blank
- A preview of the next milestone, labeled in plain words ("3 more tasks = $5")

I have tested layouts where the counter sat below the fold. Conversion to second session dropped by roughly half. Move the number above the fold and the same cohort returns.

## Visual Hierarchy of Reward

I use a three-tier color system and nothing else:

- Earned: warm amber, hex F59E0B
- In progress: neutral slate, hex 94A3B8
- Locked: deep ink, hex 1E293B with 40% opacity

No gradients on earned states. Gradients read as decorative, and decoration competes with the number. The number itself is the hero: 48px minimum on mobile, weight 700, tabular figures so digits do not jump as values change.

I keep the payout amount and the progress indicator on the same row. Separating them forces the eye to travel, and travel time is abandonment time.

## Micro-Interactions That Pay Off

Motion earns its place only when it confirms a state change. Three I keep:

1. A 200ms fill animation on the progress ring when a task completes, eased with cubic-bezier(0.4, 0, 0.2, 1)
2. A single haptic pulse on first payout, never on subsequent ones
3. A Lottie checkmark, 12 frames, playing once and holding

I removed celebration confetti after testing. It added delight for about two seconds and then trained users to expect a party for every small action, which made the normal state feel empty. Now confetti appears only on the first completed payout cycle, and never again.

## The Trade-off I Accept

Gamification can feel manipulative, and I do not pretend otherwise. My compromise is transparency: every progress bar shows the exact formula ("10 points per task, 100 points = $1"). I also cap streaks at seven consecutive completions, after which the streak resets with a clear message rather than a punishment. The limitation I accept is that this honesty caps peak engagement compared with opaque reward systems. I would rather have lower peaks and longer retention.

## A Repeatable Checklist

Before shipping any earning-motivation surface, I run this:

- Number visible without scrolling on a 360px-wide screen
- Formula stated in one sentence, no tooltip required
- One motion confirms completion; zero motions fire on failure
- Tested with five users, measuring time to first click on the earning element
- Locked states use opacity, not blur, so users can still read what they are missing

If a screen fails two of these, I rebuild it before launch.
