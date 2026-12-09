# Telegram Earning Bot — Saanchit Agents

Ek hi Telegram bot, **20 earning works**, ek team of AI agents jo sab kuch khud banati hai. Aapka kaam: sirf **Yes / No** buttons. Baaki — research, content, quality-check, publish, promotion — sab automatic.

🤖 Channel: [@saanchitagents](https://t.me/saanchitagents) · 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)

## Kaise kaam karta hai

```
GitHub Actions cron (har 30 min, zero cost)
   -> Research agent: trending topics, market/competition check
   -> Work agent: draft banata hai (article / product / digest / design ...)
   -> AI Manager: draft ko latest knowledge se QA karta hai
        reject => khud remake karwata hai (max 3 rounds)
        approve => auto-publish (ya Yes/No card, agar unsure ho)
   -> Har public content ke saath CTA footer: channel + newsletter
   -> Flywheel: content -> channel subscribers -> product buyers
```

## 19 Works

| Work | Kya karta hai | Publish kahan |
|---|---|---|
| Telegraph | Auto-generated articles | telegra.ph (zero signup) |
| dev.to | SEO-tagged AI articles | dev.to |
| Hashnode | Developer-blog articles | saanchitagents.hashnode.dev |
| WordPress | Blog posts | saanchitagents.wordpress.com |
| Bluesky | Social posts | bsky.app |
| Tumblr | Blog posts | tumblr.com |
| Buttondown | Newsletter digest | buttondown.email/saanchit |
| Gumroad | Digital products (ebook/packs) | gumroad.com |
| itch.io | Game/asset product specs + uploads | itch.io |
| Printify | Print-on-demand designs | printify.com pop-up store |
| Draft2Digital | Ebook distribution | draft2digital.com |
| Apify | Actor/scraper specs | apify.com |
| RapidAPI | API listing (OpenAPI + GitHub Pages backend) | rapidapi.com |
| Amazon Associates | Affiliate deal posts | affiliate links |
| Mini App | Telegram Mini App code | GitHub Pages |
| Stars paid content | Paid channel posts | @saanchitagents |
| Star subscriptions | Monthly subs | @saanchitagents |
| Suggested posts | Channel feed monetization | @saanchitagents |
| Ads revenue | Channel milestone tracking | @saanchitagents |
| Radar | Daily trend/market/competition research | bot reports |

## Brain chain (smartness-ranked, fail-closed)

1. **NVIDIA NIM** — `nvidia/nemotron-3-ultra-550b-a55b` (sabse smart, centre brain)
2. **Gemini** — `gemini-3.8-flash` (single optional key)
3. **Groq** — `openai/gpt-oss-120b` / `gpt-oss-20b`
4. Sab fail => human card (kuch bhi bina quality-check publish nahi hota)

AI Manager har draft ko 3 rounds tak QA karta hai; sirf approved content public jata hai.

## Setup (one-time)

1. Repo fork/clone karo, GitHub Actions already `*/30` cron pe hai.
2. `Settings -> Secrets -> Actions` me keys daalo (sab free, koi card nahi):
   `TELEGRAM_BOT_TOKEN`, `CHAT_ID`, `TELEGRAM_CHANNEL_ID`, `GROQ_API_KEY`, `NVIDIA_API_KEY`, `GEMINI_API_KEY` (optional), `DEVTO_API_KEY`, `HASHNODE_API_KEY`, `HASHNODE_HOST`, `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD`, `WORDPRESS_SITE_URL`, `WORDPRESS_ACCESS_TOKEN`, `TUMBLR_CONSUMER_KEY`, `TUMBLR_CONSUMER_SECRET`, `BUTTONDOWN_API_KEY`, `PRINTIFY_TOKEN`, `ITCHIO_API_KEY`, `ITCHIO_USER`, `GUMROAD_ACCESS_TOKEN`, `APIFY_TOKEN`, `RAPIDAPI_KEY`, `RAPIDAPI_OWNER_ID`, `GITHUB_TOKEN`.
3. Bas. Bot khud account ke andar publish karega, state repo me commit karega (`state/state.json`), CHECKPOINT.md diary likhta hai.

## Telegram control

| Command | Kaam |
|---|---|
| `/start` | Chat register |
| `/jobs` | Saare 19 works + schedule |
| `/addtopic <text>` | Naya topic |
| `/setinterval <job> <seconds>` | Schedule badlo |
| `/pending` | Queue me pade proposals |
| `/status` | Bot status |

## Marketing flywheel

- Har public post ke footer me **channel CTA + newsletter link** (manager approval ke baad inject, duplicate-safe).
- dev.to posts me **SEO tags + meta description** auto-generate.
- Content works traffic laate hain -> channel/subscribers -> product works + newsletter + Stars monetization.

## Security

- Keys sirf GitHub Secrets me — code me kabhi nahi.
- Fail-closed: brain/manager down ho to content publish NAHI hota, human card aata hai.
- ToS-safe hosting: chhote scheduled runs (30-min cron), koi keep-alive loop nahi.
