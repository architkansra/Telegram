# The Zero-Cost AI Earning System
### How I Built a 21-Channel Auto-Posting Machine for ₹0 — Lessons from 215 Rounds of Real Operation

*Price: ₹99 (launch) · 2026 Edition · Saanchit Agents*

---

## Read This First (The Honest Contract)

Most "AI earning" guides sell you a dream: press one button, money falls out. This is not that guide.

This is the operating manual of a system that has been running for real — 215+ build-and-fix rounds, hundreds of thousands of words posted across 20+ platforms, on a budget of exactly zero rupees. I will show you the architecture, the free tools, and — more valuable than any of it — **the failures**, because the failures are where the actual lessons live.

One number to set expectations honestly: on a bad day, 2 of 21 works post. On a good day, 17 of 21 do. **There has never been a 21/21 day.** Anyone promising you perfection is selling you their course, not their system. What you *can* have: a machine that never fully stops, costs nothing to run, and improves every week.

If that sounds fair, read on.

---

## Part 1 — The Architecture: Three Layers of Bread

The single biggest upgrade to my system was not a new tool. It was a mental model: **content is bread, and bread is made in layers.**

**Layer 1 — The Queue (70%).** Every article that passes all quality gates goes here first, fully finished, waiting to post. When posting time comes, it walks out the door. No last-minute cooking.

**Layer 2 — The Bank / Freezer (30%).** Every article also drops a copy in the freezer — but with one rule: **no dates, no "today," no "this week."** Frozen content must stay fresh forever. A post about "AI tools trending in December" dies in the freezer. A post about "the three habits that keep automation pipelines alive" does not.

**Layer 3 — Fresh generation.** Between posts, the machine keeps cooking. One rule: never serve stale bread. If a topic got rejected once, it goes on a 24-hour deny-list and the system picks a *new* topic next cycle — not the same one with a new angle bolted on.

Why this matters: on days when your AI providers hit their free quotas (they will — see Part 4), the queue and bank keep the channel alive anyway. **Posting should never depend on generation being healthy at the same moment.**

> The one-time setup rule: before you turn posting on, pause it, fill the queue and the bank until both are full, and only then resume. One empty day of posting beats a month of scrambling.

---

## Part 2 — The Engine: GitHub Actions, ₹0 Server

No VPS. No Raspberry Pi. The entire machine runs on GitHub Actions:

- **Cron triggers**: two runs per hour (e.g., `17,47 * * * *`)
- **Each run**: top up the queue and bank (warm-up), run one posting cycle, commit state back to the repo
- **State lives in the repo**: `state.json` holds the queue, the posted-slugs ledger, campaign data — the repo *is* the database
- **Concurrency guard**: one run at a time (`cancel-in-progress: false`), so runs never trample each other

The public website (your blog, your reports) hosts free on GitHub Pages, and every state update becomes a commit — a free, timestamped audit log of your entire operation.

**The trap that ate my system for a day:** I set `timeout-minutes: 55` on the job, and my warm-up routine could burn 38 minutes trying to fill content when the AI providers were down. Warm-up + cycle + commit = over 55 minutes → GitHub killed the job → **the state commit never ran → 26 runs cancelled in 24 hours, all their work lost.** The fix took ten minutes once I saw it: cap the warm-up window so warm-up + cycle *always* fits inside the timeout, and break out of the fill-loop when a full pass produces nothing.

> Lesson: a job that dies before it saves its state did not do its work. Budget your steps against the timeout *before* you set them.

---

## Part 3 — The Brain Army: God Eye Voting

One AI provider will rate-limit you. Ten might not. My system runs 20+ "brains" — free-tier LLM APIs (Groq, Gemini, NVIDIA NIM, OpenRouter, Cohere, Z.ai, DeepSeek, Jina, ModelScope, and more) — arranged as:

- **Rotation**: a rotating head brain takes the first shot at every task
- **God Eye voting**: for important content, several brains review the same draft and vote; drafts need consensus to pass
- **Reserve tanks**: two special providers (Kilo, Sarvam) that stay parked and *only* wake up when most of the rotation is cooling down

The discipline rules that make this survivable:

1. **Cooldowns per brain.** Every failure parks that brain for a while — 5 minutes for generic errors, 30 for rate limits.
2. **Long bench for quota-death.** HTTP 402 (out of quota), 400, and 410 (endpoint gone) are not "try again in 5 minutes" errors — they're "come back in 6 hours" errors. Before I learned this, dead providers burned a retry every 5 minutes and poisoned every run.
3. **Reserve threshold tuned generously.** My first version only woke the reserve tanks when 14 of 16 rotation brains were down. Far too late. Now the tanks wake when 12 remain. The reserve exists to be *used*, not admired.

**Where to find free tiers:** every provider above has an official free tier. Sign up directly on their sites, put keys in GitHub Secrets (never in the code, never shared), and note each tier's limit and reset window the day you get it.

---

## Part 4 — The Quality Gates: Why Nothing Stupid Goes Out

Speed without standards gets you banned or ignored. Every draft passes three gates:

1. **The Auditor** — checks structure, length, completeness. Half-written drafts go back.
2. **God Eye consensus** — multiple brains vote on whether the content is actually good and on-topic. A majority against kills the draft and blacklists the topic for 24 hours.
3. **The Humanizer** — a final pass that strips robotic AI phrasing: no emoji spam, no "In today's fast-paced world," no clichés. Readers can smell machine-written content; the humanizer exists because first drafts smell.

And a **topic loop breaker**, which saved more quota than any API fix: if brains reject a topic, that topic goes to a deny-list and the next cycle picks something genuinely new. An infinite loop of "generate → reject → regenerate the same thing" is the most expensive bug in an AI system, and the easiest one to miss.

---

## Part 5 — Distribution: 21 Works, One Funnel

Posting to nowhere is shouting in an empty stadium. The works split into two jobs:

**Traffic works** (they bring people): Telegram channel, dev.to, Hashnode, WordPress blog, Telegraph, Bluesky, Medium, Mastodon, Nostr, Pinterest, newsletter (Buttondown), itch.io, and directory listings.

**Earning works** (they take money): Amazon affiliate deals, a digital product in a shop, Telegram Stars, ad revenue share.

The rule that organizes everything: **traffic works feed earning works.** Every traffic post ends with one soft path to the earning layer — a link, a product mention, a storefront. A visitor should be able to go from reading to buying in one click.

**What actually worked for distribution (from real experience):**

- **Telegram directories**: tgstat (the big one — listing appeared in minutes), telegramhub.app (publishes instantly after a bot-verification join), telegram-store.com (OAuth connect, then auto-indexed). Telemetry and Telemetr index you automatically — zero work. Several others: simple forms, 24-hour review.
- **Search Console + Bing Webmaster**: verify the site, submit the sitemap, done in one sitting — and Bing can *import your GSC property directly*, which saves the second setup entirely.
- **GitHub profile README**: a special repo named after your username renders on your profile — free permanent billboard.
- **A linked discussion group** under your channel: gives every post a comment home and a second searchable surface.

**What I avoid on principle:** platforms that ban bots (Quora), platforms with no API (Substack), platforms requiring partner approval for automation (LinkedIn), anything needing paid tiers to function. One evening spent re-reading platform ToS saves a banned account later.

---

## Part 6 — The Filter: Only AMAR Routes Get Built

Every new channel idea goes through four questions before I build anything:

1. **Is the credential AMAR?** (permanent token, or refreshable by the bot itself?) — If the token expires in 60 days and needs a human dance to renew, it goes in the low-priority box. (I keep two boxes: *amar* = immortal routes, *nashvar* = perishable ones.)
2. **Does it have a real API?** No API, no bot, no build.
3. **Does it run without daily approvals?** If it needs a human every day, it's a job, not a system.
4. **Will the machine notice when it breaks?** Every route must report its own death on day one — expired tokens, dead links, failed posts — into a single error ledger.

Three out of four, and we build. This filter is why my system has 21 works and not 40 — and why, when a route dies, I find out from a report instead of from silence.

---

## Part 7 — The Failure Playbook (The Part You Actually Paid For)

Real incidents from real operation, and the fix for each:

| What broke | What it looked like | The fix |
|---|---|---|
| Dead providers retried forever | Same HTTP 402/410 every 5 min, all day | Quota-class errors get 6-hour cooldowns |
| Reserve tanks never woke | "All brains down" while reserves sat parked | Wake threshold: live brains ≤ 4, not ≤ 2 |
| Job timeout ate every run | 26 cancelled runs in 24h, zero completed | Cap warm-up so warm-up + cycle < job timeout |
| Topic rejection loop | Same topic regenerated and re-rejected for hours | 24h topic deny-list after consensus rejection |
| Frozen content went stale | Bank posts said "this week" weeks later | No dates in banked content, ever |
| Duplicate posts across works | Same article on three channels same hour | One campaign system, one canonical topic |
| Expired tokens discovered late | A work silently dead for days | Proactive expiry warnings 30 days ahead |

Notice the pattern: **none of these are "the AI was bad."** Every one is an operations bug — state, timing, thresholds. The AI providers were fine. The plumbing around them was the product.

---

## Part 8 — Your 30-Day Rollout

**Days 1–3: Foundations (mostly one-time manual, ~2 hours total)**
- GitHub repo + Actions enabled, secrets added
- Search Console + Bing (import from GSC), sitemap submitted
- GitHub profile README, Telegram channel + linked discussion group
- Submit to 3–5 Telegram directories (start with tgstat, telegramhub, telegram-store)

**Days 4–7: The engine**
- Warm-up routine: pause posting, fill queue + bank, resume
- Cooldowns, rotation, God Eye voting, reserve tanks — with the thresholds from Part 3
- Humanizer + auditor gates live

**Week 2: Traffic works go live**
- Blog platforms first (dev.to, Hashnode, Telegraph), then social (Bluesky, Nostr), then Pinterest/newsletter
- One cadence per work type: articles weekly, social daily, digests on their own rhythm

**Week 3: Earning layer**
- Affiliate links wired into relevant posts only (never spam-forced)
- One digital product listed (a guide like this one — you're holding the pattern)
- Storefront linked from channel description, profile README, and blog footer

**Week 4: Observation and tuning**
- Daily report: posted / not-posted / reason, per work
- Kill or fix anything red for 3+ days
- Add one new route only if it passes the 4-question filter

---

## Part 9 — The Mindset

Three rules I run by, worth more than any code:

1. **Never 19/19.** Expect 2–5 works red daily. The system's job is turning red green within 24 hours — not pretending red doesn't exist. Your daily report should show the red and its reason, every time.
2. **The report is the product.** If a work fails and nothing records why, you've lost the only thing of value in the failure: the lesson.
3. **Backup of the backup.** Every critical path has a spare — spare brains, spare providers, a queue that posts even when generation is dead. Redundancy isn't paranoia; it's the difference between a bad hour and a dead week.

---

## Start Tonight

You can have the skeleton running before bed: a repo, two cron slots, one brain, one channel, one post. It costs nothing but an evening. Mine started exactly that small.

The machine doesn't need to be perfect. It needs to be **alive, cheap, and honest about its own failures** — and then it needs you to keep turning red into green, one report at a time.

*— Built and operated over 215 rounds. Zero rupees spent. All numbers real.*
