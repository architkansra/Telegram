# Earning motivation design

# Designing Motivation for Earning Systems

I start by mapping the earning journey into concrete milestones. The first payout threshold is set at $10, the second at $50, and the final at $100. These numbers are entered into a Google Sheets workbook where conditional formatting automatically shades the row green when the corresponding amount is reached.

Next, I create a visual progress indicator. Using the HTML `<progress>` element, I embed a bar that updates its `value` attribute via a short JavaScript snippet whenever a user’s earned total changes. The bar’s maximum is 100, and I bind the JavaScript to the same Sheet that records earnings, so the visual cue stays in sync with the numbers.

Instant feedback is added through automation. A Zapier workflow watches the Sheet for the $50 milestone event and fires a Slack webhook, delivering a custom message to the user’s channel. The same workflow logs the event in an Airtable base that also stores user ID, earned amount, and timestamp.

Gamification comes next. In Canva I design three badge assets, each 128 × 128 px, representing “Beginner,” “Intermediate,” and “Expert.” The BadgeOS plugin reads the earned amount from the Sheet and awards the appropriate badge automatically when the user crosses a threshold. Badge display is handled by a simple CSS class that shows the badge icon next to the user’s profile name.

Data tracking is essential for continuous improvement. I configure Google Analytics to fire an event each time a milestone badge is earned, using event labels such as `milestone_10`, `milestone_50`, and `milestone_100`. The event count is then imported into the Airtable dashboard, where I can see which milestones drive the most engagement.

To refine the interface, I run A/B tests with Google Optimize. Variant A displays the progress bar at the top of the dashboard, while Variant B places it beside the earnings total. After collecting at least 1,000 impressions per variant, I compare conversion rates and average time to reach the $50 milestone. The test results guide which layout I keep permanently.

A concrete workflow I follow each day:

1. Update the Google Sheet with the latest earnings data (manual entry or API pull).
2. Verify that the progress bar reflects the new total.
3. Check the Airtable dashboard for any new milestone notifications.
4. Review the Google Analytics event report for badge‑earning trends.
5. Adjust the next threshold if the current one shows low uptake (e.g., change $50 to $45).

One honest limitation I face is the balance between immediacy and long‑term motivation. Setting thresholds too close together yields frequent wins but can flatten the perceived value of later achievements, making users feel the system is “easy.” Conversely, spacing milestones too far apart can demotivate users because the first win feels distant. I mitigate this by using a tiered structure—small early rewards followed by larger, spaced‑out goals—while monitoring the conversion data to ensure the trade‑off remains optimal.
