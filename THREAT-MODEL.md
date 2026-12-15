# Threat model: Telegram Earning Bot
<!-- threat-model-format: 1 -->

## System
Telegram earning bot (architkansra/Telegram) jo GitHub Actions pe cron se chalta hai:
fill/article generation (33 LLM brains rotation se), multi-platform posting, Telegram
BUY funnel (Telegram Stars ₹99/₹499 bundles), affiliate deal drafts, aur ab SENTINEL
error-hunter. Sab state plain JSON/JSONL files me repo ke andar commit hoti hai.
Non-shipping: MANUAL_ONCE.md, docs/, state archives.

## Principals
- P1 Owner (architkansra): GitHub + Telegram admin. Controls: repo push, secrets, bot commands. Trusted for: sab kuch.
- P2 Buyer (Telegram user): BUY funnel me Stars bhejta hai, commands chala sakta hai. Controls: message text, quantity, pre_checkout payload. Trusted for: sirf public BUY path.
- P3 Stranger (koi bhi Telegram user): bot ko DM kar sakta hai. Controls: message text. Trusted for: kuch nahi (R243: 16/16 admin handlers owner-gated).
- P4 Bot CI (GitHub Actions, GITHUB_TOKEN): workflows. Controls: repo contents write, state commits. Trusted for: repo state, NOT secrets exfil.

## Assets
- A1 Secrets (TELEGRAM_BOT_TOKEN, brain API keys, NOSTR_NSEC, MASTODON_TOKEN): exfil = sab platforms compromise + paisa.
- A2 Revenue state (state/*.json, buyers, conversions, bundle delivery): corruption = sale/delivery loss.
- A3 Admin control (owner-only bot handlers): bypass = stranger bot ko hijack karke post/earn kar sakta hai.
- A4 Account reputation (Telegram channel, Nostr, Mastodon): spam/ban = earning channels khatam.
- A5 GitHub Actions quota + brain API budgets: abuse = earning machine band.

## Wanted
- W1 Admin-handler auth bypass (stranger -> admin action). Where: S1. Why: R243 ke baad bhi koi naya handler gate bhool sakta hai.
- W2 Secret leakage logs/commits/messages/state me. Where: S1, S2, S3. Why: A1 sabse bada asset.
- W3 BUY funnel business-logic bugs: pre_checkout replay, quantity/price bypass, double-delivery, refund gap. Where: S1. Why: direct paisa.
- W4 Injection: LLM output -> HTML (Telegram parse_mode), shell (subprocess), file paths (state writes). Where: S1, S2. Why: bot content untrusted sources (web research) se aata hai.
- W5 CI abuse: workflow patch/PR me secret ya .github/ tampering. Where: S3. Why: P4 ke token se persist attack.
- W6 Resource exhaustion: brain-call loops, unbounded state files, PUT storms (R245 jaisa). Where: S2, S3. Why: quota = downtime.

## Not wanted
- N1 Post content ki quality/engagement (low engagement = bug nahi, product problem hai). Reason: product iterarion, security nahi.
- N2 Stranger DM me spam-bait text (R243 auth gate already blocks actions; text-only abuse accepted risk). Reason: rate-limit + gate handled.
- N3 Third-party platform (Pinterest/Medium) ke apne auth bugs jo hamare code me nahi. Reason: owner-controlled re-auth, documented.

## Validation
- V1 Finding me boundary + concrete result dikhna chahiye: kaunsa principal, kaunsa handler/function line, kya result. Sirf "best practice missing" = finding nahi.
- V2 Source review + bounded local check (python function-level test, ya log evidence errors.jsonl me). Live/shared-environment probe nahi.
- V3 Confirmed ko hi severity milti hai; needs_validation me exact missing fact likhna zaroori.

## Surfaces
### S1 Telegram bot handlers
- paths: `bot.py`, `main.py` (handler wiring), `executors.py` (delivery)
- reached by: P2, P3
- input: message text, callback data, pre_checkout_payload, payment metadata
### S2 Content pipeline
- paths: `managers.py`, `works.py`, `llm.py`, `research.py`, `trend_engine.py`, `deal_radar.py`, `anything_api.py`
- reached by: P2 (indirect via LLM/web content)
- input: web research text, LLM output, deal-page content
### S3 CI + state
- paths: `.github/workflows/*.yml`, `sentinel.py`, `state/**`, `settings.py`, `errorbox.py`
- reached by: P4, P1
- input: errors.jsonl content, patch text, state files
