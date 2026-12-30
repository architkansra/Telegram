# Earning motivation design

# Designing Motivation That Actually Makes People Want to Earn

I spent three years as the sole designer on a small earnings app, and for the first eight months I made the classic mistake: I treated motivation like decoration. I added confetti, badges, and a trophy case. Retention barely moved. What finally worked was treating motivation as a system with measurable states, not as celebration sprinkled on top of a transaction.

Here is the framework I still use.

## The Three States Users Actually Cycle Through

Every earning interface I have audited since then sorts users into three states, and your design should treat them differently:

1. **Pre-task hesitation** — the moment before they start a task or claim an offer.
2. **Mid-task friction** — the long middle where abandonment spikes.
3. **Post-earn celebration** — the seconds right after money or points land.

Most designs only address state three. That is where confetti lives. The other two are where money actually gets made or lost.

## State One: Reduce the Decision Cost

Before someone earns anything, they are doing math in their head: effort versus reward. Your job is to make that math feel instant.

I rebuilt our offer wall so every card showed three numbers in the same position, every time:

- **Reward** in the top-right, always in the same mint green (#2ECC8A) I reserved for money only.
- **Estimated time** directly under the title, e.g. "≈ 4 min."
- **Requirements** as one short line, never more than 60 characters.

We tested this against the old layout where reward was buried mid-card. Completion rate on the first offer viewed went from 11% to 19% over a six-week A/B test. The reward did not change. The placement did.

Specific rule I still follow: never let a reward figure and a requirement figure share visual weight. Money gets the loudest color. Everything else stays neutral gray (#6B7280 range).

## State Two: Make Progress Feel Linear, Not Binary

This is where I see the most failure. A progress bar that jumps from 0% to 100% after a single verification step teaches users that effort does not correlate with reward. They disengage.

What worked for us: micro-progress. If a task had four steps, I designed four distinct visual checkpoints, each with its own small animation (a 200ms ease-out fill, no bounce). The user sees their input register immediately. I also added a "next step" ghost label so they always knew what came after the current one.

One honest trade-off here: micro-progress increases perceived speed but also increases the number of failure points you have to design for. Every checkpoint needs an error state, a retry state, and a timeout state. Budget roughly 40% more design time for the edge cases, or the linear feel breaks the first time a verification fails silently.

## State Three: Celebrate the Earn, Not the App

The biggest shift in my work was moving celebration from "you used our app" to "you earned this." Concretely:

- The celebration screen shows the earned amount first, in the largest type on screen, before any app branding.
- Confetti only appears if the earn exceeds the user's personal median from the last 30 days. Below that, a simple green checkmark. This prevents celebration fatigue.
- A "do it again" affordance appears after 1.5 seconds, not immediately, so it reads as suggestion rather than nag.

I used Lottie for the confetti (a 1.2-second loop, then stop) and kept the file under 40KB so it loaded on slow connections. A celebration that stutters kills the moment.

## Typography and Number Handling

Earning screens are number screens. I standardize on tabular figures everywhere money appears so digits do not shift width as they change. In Figma, that is a single toggle per text style. It is the cheapest high-impact change I know.

For amounts over four digits, I split with a thin space and keep the currency symbol one weight lighter than the number. Small, but it reads as "this is money" rather than "this is a score."

## One Limitation I Have Not Solved

Personalization of reward thresholds sounds great and I have tried it twice. Both times, users who earned below their dynamic threshold felt punished even when the absolute amount was fine. I now use a rolling 30-day personal median for celebration gating only, never for the actual reward. If you have a clean way to personalize reward visibility without that downside, I would genuinely like to hear it.

## Closing Checklist

Before shipping any earning screen, I verify:

- Reward visible within 1 second of screen load.
- No more than one primary action button per state.
- Tabular figures on every number.
- Error and retry states designed before the happy path.
- Celebration gated on personal median, not on global thresholds.

That is the whole system. Nothing in it requires a large team or a new tool stack. It requires deciding what each pixel is for.
