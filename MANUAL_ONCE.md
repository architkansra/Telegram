# MANUAL_ONCE.md — Owner ka Master Manual List

> **Rule:** Jo kaam sirf owner kar sakta hai, wo YAHAN likha jayega — dimaag nahi, system yaad rakhega.
> Kaam hone pe `[ ]` ko `[x]` karo. Bot ka auto-generated list `state/pending_manual.json` me hai (ye file uski master copy hai).
> Update: 2026-12-13 (R215)

## ABHI OPEN (karna hai)

| [ ] | Kaam | Kab/Kaise | Status note |
|---|---|---|---|
| [ ] | **PINTEREST_TOKEN re-auth** | Pinterest developer app → naya long-life token → GitHub Secrets update | token 12-10 ko mara; re-auth pe isko AMAR banao (refresh-token flow) |
| [ ] | **MEDIUM_TOKEN** add karo | medium.com → Settings → Integration tokens → GitHub Secrets `MEDIUM_TOKEN` | Day-2 poster ka gate |
| [ ] | **MASTODON_TOKEN + MASTODON_BASE** add karo | mastodon.social → Preferences → Development → new app → GitHub Secrets | Day-2 poster ka gate |
| [ ] | **Trend Engine search keys** (R242, optional but recommended) | GitHub Secrets me ye 8 daalo (jo mile, jitne mile — sab optional): `TAVILY_API_KEY`, `BRAVE_API_KEY`, `EXA_API_KEY`, `FIRECRAWL_API_KEY`, `LINKUP_API_KEY`, `SERPSEARCH_API_KEY`, `PARALLEL_API_KEY`, `QSTASH_TOKEN` (qstash queue hai, search nahi — rakhna ho to) | bina keys Trend Engine khali chalega (crash nahi); keys dalté hi radar/suggestion feeds me live search topics aa jayenge |
| [ ] | **telegramgroups.co retry** | unki maintenance khatam hone pe channel submit | directory #1, paused tha |
| [ ] | **Digital product UPLOAD karo** (draft READY ✅) | `products/zero-cost-ai-earning-guide/` me GUIDE + SHOP_LISTING + TELEGRAM_LAUNCH_POST ready — adminhub Shop/Gumroad pe upload karo, price ₹99 launch, Telegram post me [AAPKA_SHOP_LINK_YAHAN] badlo | sirf upload tera kaam, baaki sab taiyar |
| [ ] | **Day-3: Meta app** (Threads/Instagram/FB) | developers.facebook.com → app banao → keys GitHub Secrets me | 3 channels ek app se |
| [ ] | **Day-3: Sender email** | sender.net → 2500 subs free → API key GitHub Secrets | newsletter lane |
| [ ] | **Day-4: video lanes** (YouTube Shorts app, Odysee, Dailymotion, Vimeo) | ek-ek app + key, jab Day-2/3 complete ho | baad me |

## DONE ✅ (dubara MAT uthana)

- [x] Google Search Console — verified (sahi account) + sitemap submitted
- [x] Bing Webmaster — GSC import + sitemap Success (3 URLs)
- [x] GitHub profile README (architkansra/architkansra) — LIVE
- [x] Telegram Discussion Group — t.me/saanchitagents_club (public, linked)
- [x] telegramhub.app — LIVE (category AI & Tech)
- [x] tgstat.com — submitted (10 min me live)
- [x] telegram-store.com — auto-indexed LIVE
- [x] telemetryapp.io + telemetr.io — auto-index (kuch nahi karna)
- [x] tdirectory.me + tgmania.com — submitted, review me
- [x] adminhub workspace + cross-promo bot — proposals OFF until 500+ members
- [x] AMAZON_PARTNER_TAG — saanchitagent-21 added
- [x] telegramindex.com — skip (final decision)
- [x] Quora/Substack/LinkedIn/FB-groups/TikTok etc. — FILTERED OUT (violation/no-API) — dobara mat uthana

## AMAR vs NASHVAR (naya rasta lagane se pehle dekho)

| AMAR (priority) — ek baar daalo, kabhi nahi marta | NASHVAR (low priority) — marta rehta hai |
|---|---|
| devto key, Bluesky app-password, WordPress token | Pinterest OAuth (short-life) |
| Nostr keypair, Telegram bot token, GitHub token | koi bhi 60-din se chhota access token |
| Directories, GSC, Bing, profile README, group | "retry later" wale kaam |

**NASHVAR ka rule:** use karo TO sirf refresh-token flow ke saath (ek baar consent, bot khud refresh kare) — warna low-priority dabbe me.

## NAYE RASTE KA 4-SAWAL FILTER (jo 3 pass kare, wahi banate)

1. Token **AMAR** hai? (permanent ya refreshable?) — nahi to low priority
2. **Bot se post** hota hai? (official API hai?) — nahi to skip
3. **Bina roz-approval** chalega? — nahi to MANUAL_ONCE me, kaam ≤2 min hona chahiye
4. **Mare to bot pehle din batayega?** (expiry/errorbox me dikhe?) — nahi to pehle wire karo

## FILTERED OUT (dobara research MAT karna)

Quora (bot ban) · Substack (no API) · LinkedIn (partner approval bina violation) · FB Groups (API band 2024) · WhatsApp/HN/Rumble/Snap (hands-free nahi) · ThereIsAnAIForThat/Toolify/BetaList (paid) · TikTok (India ban) · Tumblr (violated — recheck denied)
