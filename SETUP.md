# Key Setup Tracker

Har platform ka account banao, key generate karo, aur mujhe do — main GitHub secrets me store kar dunga.

Status legend: `[ ] pending | [x] done`

## Phase 1 — Aaj (20 min, sabse aasan)

- [ ] **Telegram Bot** -> `TELEGRAM_BOT_TOKEN` + `CHAT_ID`
      @BotFather -> /newbot -> token copy | @userinfobot -> /start -> Id copy
- [ ] **Telegram Channel** (deals/posting ke liye) -> `TELEGRAM_CHANNEL_ID`
      Channel banao -> bot ko admin banao (post permission) -> @username ya -100... id
- [x] **Bluesky** -> `BLUESKY_HANDLE` + `BLUESKY_APP_PASSWORD`
      bsky.app signup (email only) -> Settings -> App Passwords -> generate
- [x] **dev.to** -> `DEVTO_API_KEY`
      dev.to signup -> Settings -> Extensions -> DEV Community API Keys -> generate

## Phase 2 — Is hafte (30 min)

- [x] **WordPress.com** -> `WORDPRESS_SITE_URL` + `WORDPRESS_ACCESS_TOKEN`
      developer.wordpress.com/apps OAuth app -> authorize -> Bearer token (free plan pe kaam karta hai)
- [x] **Tumblr** -> `TUMBLR_CONSUMER_KEY` + `TUMBLR_CONSUMER_SECRET`
      tumblr.com signup -> tumblr.com/oauth/apps -> register app -> keys (access token baad me, bot live hote waqt)
- [x] **Printify** -> `PRINTIFY_TOKEN`
      printify.com signup -> Pop-Up Store ("Nice-list Swag") -> Personal access token; SHOP_ID bot khud discover karega
- [x] **Buttondown** (newsletter) -> `BUTTONDOWN_API_KEY`
      buttondown.com signup (free 100 subs) -> Settings -> API keys
- [x] **itch.io** (digital products) -> `ITCHIO_API_KEY` + `ITCHIO_USER`
      itch.io signup -> user settings -> API keys -> generate

## Phase 3 — Advanced (jab Phase 1-2 chal raha ho)

- [x] **Gumroad** -> `GUMROAD_ACCESS_TOKEN`
      gumroad.com signup (free) -> Advanced settings -> application -> Generate access token
      (Draft2Digital REJECTED: $20 fee | Leanpub REJECTED: API sirf Pro paid plan me)
      NOTE: Gumroad API product-create nahi karta — product publish 1 manual click, baaki automation pe
- [x] **Apify** (actors becho) -> `APIFY_TOKEN`
      apify.com signup -> Settings -> Integrations -> API token
- [ ] **RapidAPI** (API becho) -> apna Workers endpoint + `RAPIDAPI_APP_NAME`
      Cloudflare Workers free deploy -> rapidapi.com/studio -> import OpenAPI
- [x] **Amazon Associates** (deals channel ke liye) -> `AMAZON_PARTNER_TAG`
      affiliate-program.amazon.in signup -> Associate ID: sanchitagent-21
- [ ] **GitHub Sponsors** -> koi key nahi (same repo) — bas Sponsors profile enable karo
- [ ] **Telegram Mini App** -> bot ke andar hi banta hai — alag key nahi

## Conditional (approval ke baad)

- [ ] Threads (Meta app review)
- [ ] Pinterest (standard API access approval)
- [ ] Whop (dashboard listing)

## Rules

- Keys kabhi code me nahi — sirf GitHub Secrets / .env me
- Main key chat me paste karke bhej sakte ho, main turant secret set kar dunga
- Ya khud daalo: Settings -> Secrets and variables -> Actions -> New repository secret
