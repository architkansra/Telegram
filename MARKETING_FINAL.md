# FINAL AUTOPILOT MARKETING LIST v3 — 20 channels (deep policy-verified)

Filter rule: (1) platform ki official API ya official tool, (2) ToS automation
allow kare, (3) ongoing manual na maange. Har channel ki CURRENT policy check
ki gayi hai (2025-26 updates) — v1 se Reddit aur Medium FILTERED OUT, 5
channels CONDITIONAL me chale gaye. v3 = dobara deep verification, har green
channel ka ToS/API evidence verify ho chuka (neeche per-channel notes).

## VERIFICATION PROOF (v3 deep check)

- Tumblr — API License Agreement me spam = "numerous substantially identical
  posts" + "unnaturally short period" me bahut actions. Bot har baar UNIQUE
  article + normal rate bhejta hai = compliant. Affiliate links allowed
  (Tumblr khud apna affiliate code laga deta hai agar user ka na ho).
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
- Reddit (filtered) — Nov 2025 Responsible Builder Policy: pre-approval
  ticket, free tier non-commercial only, commercial = paid contract.
- Medium (filtered) — Jan 2025 se naye integration tokens band, API no
  longer supported.

Legend: KEY = ek baar account/API key dena hai, fir bot hamesha khud chalayega.
BUILD = bot me poster feature banana hai (devto pattern).
CONDITIONAL = official API hai, par public posting se pehle platform ka
approval/review chahiye (one-time manual step).

## A. FULLY GREEN — total autopilot (15 channels)

| # | Channel | Type | Kya karna hai |
|---|---------|------|----------------|
| 1 | Tumblr | KEY + BUILD | API key, bot poster |
| 2 | Mastodon | KEY + BUILD | Account + key, bot poster |
| 3 | Threads | KEY + BUILD | Meta app banao — apna profile pe NO app review, 250 posts/din |
| 4 | Telegram Discussion Group | 1TIME setup | Channel se linked group banao |
| 5 | Pixelfed | KEY + BUILD | Account + token (open API) |
| 6 | Nostr | KEY + BUILD | Key pair, koi permission nahi chahiye |
| 7 | MINDS | KEY + BUILD | API key |
| 8 | Odysee | KEY + BUILD | API key (Arweave pe shift 2024) |
| 9 | Dailymotion | KEY + BUILD | Official upload API, free |
| 10 | Podcast (RSS.com route) | BUILD | TTS-audio feature (articles -> audio -> RSS) |
| 11 | RSS relay | 1TIME setup | WP pe Blog2Social/Jetpack — 15+ networks |
| 12 | Sender (email) | 1TIME setup | 2500 subs free + automation |
| 13 | GitHub profile README | 1TIME setup | Channel + storefront link |
| 14 | Telegram directories x11 | 1TIME setup | Har site pe channel submit |
| 15 | Search Console + Bing Webmaster | 1TIME setup | Sitemap submit — SEO base |

## B. CONDITIONAL — API allowed, par approval ke baad hi public posting

| # | Channel | Kya rok raha hai (updated policy) |
|---|---------|-----------------------------------|
| 16 | Pinterest | Trial access me pins SANDBOX hain (sirf khud ko dikhte hain); public pins ke liye Standard approval = video demo + review |
| 17 | Instagram | Meta App Review + business verification + screencast chahiye |
| 18 | Facebook Page | Meta App Review chahiye (page publish permission) |
| 19 | YouTube Shorts | Unverified API project = uploads PRIVATE rehte hain jab tak project audit pass na ho; inauthentic content policy (July 2025) mass-AI content pakadti hai; AI disclosure zaroori |
| 20 | Vimeo | Free plan pe API upload access = support ticket + approval |

## FAULTY-FREE ORDER (pehle kya, baad me kya)

1. Pehla din: #13 GitHub README + #14 Telegram directories + #4 group + #15
   Search Console — inme bot ki zarurat nahi, 1 ghante me audience base ready.
2. Dusre din: #1 Tumblr + #2 Mastodon keys — bot poster works bana ke chalu
   karunga (devto pattern). #3 Threads bhi isi din (sirf Meta app banana hai).
3. Teesre din: #5-#9 (Pixelfed, Nostr, MINDS, Odysee, Dailymotion) keys +
   #11 RSS relay + #12 Sender.
4. Baad me: #10 podcast + B section ke conditional (#16-#20) — approval
   milte hi bot poster ready karta jaunga.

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
