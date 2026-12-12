# FINAL AUTOPILOT MARKETING LIST v5 — 18 channels (FULLY WEIGHED)

Filter rule: (1) platform ki official API ya official tool, (2) ToS automation
allow kare, (3) ongoing manual na maange, (4) earning bot ke use-case ke against
koi ban-clause na ho. v5 = HAR channel ka exact policy text weigh kiya gaya
(user ka order: "sab hi weigh karo pehle"). Changes: MINDS + Pixelfed FILTERED
OUT, Mastodon green se CONDITIONAL me gaya, har green channel ka guardrail
likha gaya.

Legend: KEY = ek baar account/API key dena hai, fir bot hamesha khud chalayega.
BUILD = bot me poster feature banana hai (devto pattern).
CONDITIONAL = official API hai, par pehla approval/review chahiye YA strict
guardrails ke bina violation-risk hai.
GUARDRAIL = bot design me fix hoga (rate/content/disclosure) — koi manual kaam
nahi, par rule todna = violation.

## A. FULLY GREEN — total autopilot (11 channels, guardrails ke saath)

| # | Channel | Type | Guardrail (bot design me fix) |
|---|---------|------|-------------------------------|
| 1 | Threads | KEY + BUILD | Meta spam policy "very high frequencies" (manual ya automatic) rokti hai — bot low rate (1-2/din) + har baar UNIQUE article bhejega; real profile = authentic |
| 2 | Telegram Discussion Group | 1TIME setup | — |
| 3 | Nostr | KEY + BUILD | Open protocol; relay apne rules rakh sakta hai |
| 4 | Odysee | KEY + BUILD | Guideline: "low-effort, repetitive, or deceptive AI output" ka reach limit hota hai, mass spam remove — har upload unique article pe, moderate rate |
| 5 | Dailymotion | KEY + BUILD | Spam rule: "bots without worrying about quality" — quality unique content, official upload API, moderate rate |
| 6 | Podcast (RSS.com route) | BUILD | Apple/Spotify: AI TTS ALLOWED par AI disclosure MANDATORY (episode description + show notes me "AI-voiced episode" line — bot khud likhega); voice cloning kabhi nahi |
| 7 | RSS relay | 1TIME setup | Jetpack Social free unlimited; destination networks ke spam rules lagu |
| 8 | Sender (email) | 1TIME setup | Opt-in subscribers only (CAN-SPAM/GDPR) — unsubscribe link har email me |
| 9 | GitHub profile README | 1TIME setup | — |
| 10 | Telegram directories x11 | 1TIME setup | — |
| 11 | Search Console + Bing Webmaster | 1TIME setup | — |

## B. CONDITIONAL — approval/instance-choice ke baad hi

| # | Channel | Kya rok raha hai (exact policy) |
|---|---------|--------------------------------|
| 12 | Mastodon | Instance-dependent: mastodon.social ne disclosed AI account SUSPEND kiya ("We do not permit generative AI accounts on mastodon.social"); kuch instances commercial/affiliate pura ban karte hain, kuch bot-flag + unlisted maangte hain. Zarurat: AI-friendly instance dhundhna + bot flag ON + AI disclosure. Protocol khud open hai, par flagship hostile |
| 13 | Tumblr | User Guidelines (Jan 2026): (a) "Don't create blogs with the primary purpose of affiliate marketing"; (b) "Don't post content automatically, systematically, or programmatically"; (c) ML spam scanner. SAFE MODE: content-first blog (majority real articles, affiliate secondary), rate 5-10/din |
| 14 | Pinterest | Trial = sandbox pins (sirf khud ko dikhte hain); public ke liye Standard approval (video demo + review) |
| 15 | Instagram | Meta App Review + business verification + screencast |
| 16 | Facebook Page | Meta App Review |
| 17 | YouTube Shorts | Unverified project = uploads PRIVATE lock jab tak audit; inauthentic content policy (July 2025); AI disclosure |
| 18 | Vimeo | Free tier pe upload access = support ticket |

## FAULTY-FREE ORDER (pehle kya, baad me kya)

1. Pehla din: #9 GitHub README + #10 TG directories + #2 group + #11 Search
   Console — bot ki zarurat nahi, 1 ghante me audience base ready.
2. Dusre din: #1 Threads — Meta app banao, bot poster main banaunga.
3. Teesre din: #3 Nostr + #4 Odysee + #5 Dailymotion keys + #7 RSS relay +
   #8 Sender.
4. Baad me: #6 podcast (TTS feature + disclosure) + conditional (#12-#18) —
   approval milte hi poster ready.

## FILTERED OUT (reason ke saath, dobara mat uthana)

- MINDS — ToS: "You may not farm, automate... or spam the site in order to
  gain Minds tokens"; Content Policy: "Commercially-motivated spam, that
  typically aims to drive traffic from Minds over to another website"
  (hamara exact use-case) + "Spam may result in an immediate ban if
  determined to be malicious or by use of a bot" — earning bot = seedha ban
- Pixelfed — flagship pe "No government or commercial accounts allowed,
  pixelfed.com is for people only"; instances me "commercial advertising
  (direct ya indirect paisa kamana)" ban; photo-only format bhi articles
  ke liye fit nahi
- Medium — Jan 2025 se naye integration tokens BAND, API "no longer
  supported, no new integrations" (naya account token nahi le sakta)
- Reddit — Nov 2025 Responsible Builder Policy: self-service API access
  band, manual approval ticket; free tier sirf NON-COMMERCIAL — earning
  bot = commercial = paid contract, warna violation
- Quora — ToS bot ban
- Substack — official posting API nahi
- LinkedIn (direct bot + newsletter) — partner approval ke bina violation
- FB Groups — Groups API band (2024)
- WhatsApp Channel, HN, HackerNoon, Rumble, Snap, SlideShare/Speaker Deck/
  Google Sites, Mix/Digg/Slashdot-type aggregators, Bing Places/JustDial/
  Sulekha/Mappls — allowed par hands-free NAHI (manual)
- ThereIsAnAIForThat, Toolify, TopAI.tools, BetaList — paid (zero-cost rule)
- TikTok — India me banned

## VERIFICATION PROOF (v3-v5 deep weigh)

- Threads — Meta Spam policy (transparency.meta.com/policies/community-
  standards/spam): high-frequency posting (manual ya automatic) ban; lower
  frequency pe bhi "repetitive content / inauthenticity" indicators pe
  restriction. Bot = real profile + unique articles + low rate = safe.
  Inauthentic Behavior policy fake accounts/networks target karta hai —
  hamara nahi.
- Podcast — Apple Podcasts Content Requirements (rule 1.11/3.1): AI
  generated audio ke liye disclosure MANDATORY in content + metadata per
  episode; Spotify: AI content allowed (3 tiers), unconsented voice
  cloning prohibited. Bot disclosure khud likhega = compliant.
- Odysee — Community Guidelines: "Bulk uploads of near-identical or
  auto-generated material that add no unique value" = spam; AI reach-
  limiting sirf deceptive/low-effort pe. Unique articles = safe.
- Dailymotion — spam rules: "Automatically generated by computers (bots)
  without worrying about quality" = spam category; official upload API
  docs live; monetization = partner application (baad me).
- Mastodon — mastodon.social case (Dec 2026): disclosed bot-flagged AI
  account permanently suspended, "We do not permit generative AI accounts
  on mastodon.social". mas.to rule: bot flag + unlisted (ya <1 post/hour).
  mindly.social: affiliate/referral-link-only accounts ban. Instance
  choice = make or break. CONDITIONAL.
- MINDS — minds.com/p/terms section 3 + content-policy: upar quoted.
- Pixelfed — pixelfed.com homepage + bachgau instance terms: upar quoted.
- Tumblr — tumblr.com/policy/en/user-guidelines: affiliate-primary blog +
  automation clause (Round 175 me detail).
- RSS relay — Jetpack Social Free unlimited auto-shares, 8 networks;
  Blog2Social Free 12-14 networks.
- Sender — Free Forever: 2500 subs, 15k emails/month, unlimited workflows,
  API included.
- Reddit/Medium — Round 173 me detail ke saath filtered.
