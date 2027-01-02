# Automation tips

# Automation Tips That Actually Save Me Time

I run a small automated content system, and for the first two months I kept adding tools until nothing worked reliably. The fix was not more automation. It was less, applied in the right places.

Here are the practices that survived.

## Automate the handoffs, not the decisions

I used to try to automate entire workflows end to end. That meant one failure anywhere broke everything downstream. Now I automate only the handoffs between steps that humans do well and machines do well. For example, I still write the first draft of every piece. The system then handles tagging, formatting, and publishing. Decisions about tone, angle, and whether something is worth publishing stay with me. This cut my failure rate roughly in half.

## One source of truth for every config

I keep all environment variables, API keys, and timing settings in one file. Not three. Not scattered across a dashboard and two config files. When I need to change a posting interval, I change it in one place. The practical benefit: I can onboard a new machine in about ten minutes by copying one file.

## Idempotent jobs with retries and backoff

Every scheduled job I run is idempotent, meaning running it twice produces the same result. I wrap each external call in a retry with exponential backoff, capped at three attempts. I learned this after a single rate-limit response from a social platform caused a cascade that posted the same content four times. Idempotency plus capped retries eliminated duplicate posts entirely.

## Log the boring things

I log every publish, every skip, and every retry. Not just errors. The skips matter more, because a skip usually means my content filter rejected something and I want to know why. I keep logs for 30 days in plain text. JSON logs sound better but plain text is searchable with grep on any machine without parsing.

## A single queue, not many

I tried parallel queues per platform. It doubled complexity without doubling throughput. Now I use one queue. Items are processed in order, routed to the right destination by a small router. If one destination is down, items wait rather than failing. Throughput dropped about 15 percent. Reliability went up dramatically.

## The trade-off

The honest cost: this setup is slower to build than a point-and-click automation tool. I spent roughly a weekend on it. If you publish once a month, that weekend is not worth it. If you publish daily or more, it pays for itself within two weeks. Pick based on your actual frequency, not your hoped-for one.
