# FINAL AUTOPILOT MARKETING LIST v4 — 20 channels (deep policy-verified)

Filter rule: (1) platform ki official API ya official tool, (2) ToS automation
allow kare, (3) ongoing manual na maange. v4 change: TUMBLR green se CONDITIONAL
me gaya — user ne flag kiya, deep check ne confirm kiya (neeche reason).

Legend: KEY = ek baar account/API key dena hai, fir bot hamesha khud chalayega.
BUILD = bot me poster feature banana hai (devto pattern).
CONDITIONAL = official API hai, par pehla approval/review chahiye YA strict
guardrails ke bina violation-risk hai.

## A. FULLY GREEN — total autopilot (14 channels)

| # | Channel | Type | Kya karna hai |
|---|---------|------|----------------|
| 1 | Mastodon | KEY + BUILD | Account + key, bot poster (open API) |
| 2 | Threads | KEY + BUILD | Meta app banao — apna profile pe NO app review, 250 posts/din |
| 3 | Telegram Discussion Group | 1TIME setup | Channel se linked group banao |
| 4 | Pixelfed | KEY + BUILD | Account + token (official API docs live) |
| 5 | Nostr | KEY + BUILD | Key pair, koi permission nahi chahiye |
| 6 | MINDS | KEY + BUILD | API key (developers.minds.com live) |
| 7 | Odysee | KEY + BUILD | API/SDK live (Arweave pe shift 2024) |
| 8 | Dailymotion | KEY + BUILD | Official upload API, free |
| 9 | Podcast (RSS.com route) | BUILD | TTS-audio feature (articles -> audio -> RSS) |
| 10 | RSS relay | 1TIME setup | Jetpack Social free = unlimited auto-shares, 8 networks |
| 11 | Sender (email) | 1TIME setup | 2500 subs, 15k emails/month, unlimited workflows |
| 12 | GitHub profile README | 1TIME setup | Channel + storefront link |
| 13 | Telegram directories x11 | 1TIME setup | Har site pe channel submit |
| 14 | Search Console + Bing Webmaster | 1TIME setup | Sitemap submit — SEO base |

## B. CONDITIONAL — API allowed, par approval/guardrails ke baad hi

| # | Channel | Kya rok raha hai (updated policy) |
|---|---------|-----------------------------------|
| 15 | Tumblr | User Guidelines (Jan 2026 update) me: (a) "Don't create blogs with the primary purpose of affiliate marketing" — earning blog iska seedha target hai; (b) "Don't post content automatically, systematically, or programmatically"; (c) ML spam scanner repetitive posting flag karta hai. SAFE MODE: blog CONTENT-FIRST hona chahiye (majority real articles, affiliate links secondary + transparent), rate low (5-10/din queue). Bina ye guardrails ke risk hai — strict rule ke hisaab se ab trusted nahi |
| 16 | Pinterest | Trial access me pins SANDBOX hain (sirf khud ko dikhte hain); public pins ke liye Standard approval = video demo + review |
| 17 | Instagram | Meta App Review + business verification + screencast chahiye |
| 18 | Facebook Page | Meta App Review chahiye (page publish permission) |
| 19 | YouTube Shorts | Unverified API project = uploads PRIVATE rehte hain jab tak project audit pass na ho; inauthentic content policy (July 2025) mass-AI content pakadti hai; AI disclosure zaroori |
| 20 | Vimeo | Free plan pe API upload access = support ticket + approval |

## FAULTY-FREE ORDER (pehle kya, baad me kya)

1. Pehla din: #12 GitHub README + #13 Telegram directories + #3 group + #14
   Search Console — inme bot ki zarurat nahi, 1 ghante me audience base ready.
2. Dusre din: #1 Mastodon + #2 Threads keys — bot poster works bana ke chalu
   karunga (devto pattern).
3. Teesre din: #4-#8 (Pixelfed, Nostr, MINDS, Odysee, Dailymotion) keys +
   #10 RSS relay + #11 Sender.
4. Baad me: #9 podcast + B section ke conditional (#15-#20) — Tumblr sirf
   content-first guardrails ke saath, approval wale approval ke baad.

## FILTERED OUT (reason ke saath, dobara mat uthana)

- Medium — Jan 2025 se naye integration tokens BAND, API "no longer
  supported, no new integrations" (naya account token nahi le sakta)
- Reddit — Nov 2025 Responsible Builder Policy: self-service API access
  band, har naye OAuth client ke liye manual approval ticket (silent
  rejection risk); free tier sirf NON-COMMERCIAL — earning bot = commercial
  = separate paid contract, warna violation
- Quora — ToS bot ban
- Substack — official posting API nahi
- LinkedIn (direct bot + newsletter) — partner approval ke bina violation
- FB Groups — Groups API band (2024)
- WhatsApp Channel, HN, HackerNoon, Rumble, Snap, SlideShare/Speaker Deck/
  Google Sites, Mix/Digg/Slashdot-type aggregators, Bing Places/JustDial/
  Sulekha/Mappls — allowed par hands-free NAHI (manual)
- ThereIsAnAIForThat, Toolify, TopAI.tools, BetaList — paid (zero-cost rule)
- TikTok — India me banned

## VERIFICATION PROOF (v3 + v4 deep check)

- Mastodon/Pixelfed — dono open-source; Pixelfed ka official API docs live
  (developers.pixelfed.org), Mastodon-compatible publish endpoint.
- Threads — apna profile pe NO app review (Meta docs); 250 posts/din; 5
  unique links max per post; token 60-din refresh.
- MINDS — developers.minds.com + api.minds.com live, open-source.
- Odysee — API/SDK live (OdyseeTeam/odysee-api), community auto-uploaders
  chal rahe hain.
- Podcast — RSS.com ka Nov 2025 "Free" plan: unlimited episodes, unlimited
  audio, Apple/Spotify/Amazon auto-distribution. Watch item: kisi user ne
  report kiya ki 2nd episode se pehle card maang sakte hain (charge nahi
  karte) — agar aisa ho to Spotify for Creators free fallback hai.
- RSS relay — Jetpack Social Free: UNLIMITED auto-shares (limits hata
  di), 8 networks (FB, Instagram, Threads, Bluesky, LinkedIn, Mastodon,
  Nextdoor, Tumblr); Blog2Social Free: 12-14 networks.
- Sender — Free Forever: 2500 subs, 15,000 emails/month, UNLIMITED
  automation workflows, API included, no credit card.
- Tumblr (downgraded v4) — tumblr.com/policy/en/user-guidelines:
  "Don't create blogs with the primary purpose of affiliate marketing";
  "Mass Registration or Automation: Don't register accounts or post
  content automatically, systematically, or programmatically". Tumblr
  ka official API automation license deta hai, par affiliate-primary
  blog clause + ML spam scanner ka risk strict filter me fail.
- Reddit (filtered) — Nov 2025 Responsible Builder Policy: pre-approval
  ticket, free tier non-commercial only, commercial = paid contract.
- Medium (filtered) — Jan 2025 se naye integration tokens band, API no
  longer supported.
