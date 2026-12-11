📊 MASTER REPORT — 11 Dec 2026, 14:54 IST (har 30 min) | build 784889d

━━━━━━━━━━━━━━━━━━━━

🤖 Bot: ALIVE (4 min pehle run)
⚙️ Last Actions: in_progress, 4 min pehle
🔁 Runs 24h: 29 ok / 0 fail / 0 cancel (24h)
⏳ Queued: 3
📄 Pages: live (HTTP 200) https://architkansra.github.io/Telegram/
📦 Last commit: 0 min pehle
📊 Aaj: posted 7 / failed 45 / draft 0 (planned ~53.5)
💰 Earnings: gumroad: 0, buttondown_subs: 0, printify: 0
✅ Approvals pending: 0
🧠 Brain 24h: 🔴 64 fail - 🔴 content ruk sakta hai
🧠 Brains: NVIDIA 🧊 | Gemini 🧊 | Groq ✅ | OpenRouter ✅ | Cloudflare 🧊 | SambaNova 🧊 | Cohere ✅ | Z.ai 🧊 | DeepSeek 🧊 | Jina 🧊 | Ollama 🧊 | Plugsky 🧊 | GitHub 🧊 (🧊 cooldown: NVIDIA, Gemini, Cloudflare, SambaNova, Z.ai, DeepSeek, Jina, Ollama, Plugsky, GitHub)
⚖️ Pace overrides: 3 works slowed (manager autofix)
⏰ Missed: wordpress (14h)
🔑 Tokens: 🔴 PINTEREST_TOKEN EXPIRED
📣 Channel: 2 members
📧 Newsletter: 0 subscribers
🧯 Error budget (24h): 400 errors (stars_paid_media x81, telegraph x77, brain x64) - auto-heal/repost cycle me

━━━━━━━━━━━━━━━━━━━━

🕵️ AUDITOR: 20🟢 0⚠️ 0🔴 managers
   ⚠️ pending manual kaam: 315 (/reminders se list)
   ⚠️ overdue works: wordpress (14h)
   ⚠️ escalations pending (manual/Mistral): social x20, suggestion_manager x20, pod_design_listing x17, gumroad x16, expiry x16, printify x15

━━━━━━━━━━━━━━━━━━━━

🧑‍💼 MANAGERS (5 works me dikkat, 3 theek):
   🔴 hashnode (5/day): 0✓/2✗
   🔴 pinterest (5/day): 0✓/1✗
   🔴 wordpress (5/day): 0✓/0✗, 14h se run nahi
   🔴 affiliate_deals (5/day): 0✓/1✗
   🔴 printify (6/day): 0✓/41✗
   🟢 Theek: telegraph (4/day), telegram_channel (5/day), stars_paid_media (4/day)
   🔗 telegraph (4/day): 2✓ - https://telegra.ph/Reconstructing-molecular-structures-with-AI---OpenA
   🔗 telegram_channel (5/day): 1✓ - https://t.me/saanchitagents/13

━━━━━━━━━━━━━━━━━━━━

💣 BOMBS 24h: 60 total - brain x15, stars_paid_media x8, social x7
   events: manager_escalate x192, radar_source x3, post_retry x2, reject x1, drafted x1

━━━━━━━━━━━━━━━━━━━━

🔬 PROCESS AUDIT (research→draft→dupe→QA, har post pe mandatory):
Score: 2/10 works full process follow kar rahe hain
Violations: 9 aaj

━━━━━━━━━━━━━━━━━━━━

👁️ ACCOUNT WATCHER (har account ka error/duplicate nazar):
Accounts: 7 checked
Issues: 1 aaj (delete/fix-repost reminders pending_manual me add)

━━━━━━━━━━━━━━━━━━━━

🔭 LIVE PEEK (web se live post ka brain-verdict):
Works: 6 total (round-robin, har work ~2 ghante me peek hota hai)
Orders: 5 fix/delete (bombs + reminders me bhi gaye)

🔴 Theek-karo/hatao orders:
- [telegraph]: FIX (broken): The post ends abruptly mid-sentence with 'six mon' and has duplicate header text at the start.
- [affiliate_deals]: FIX (garbled): Post shows raw Telegram embed script code instead of rendered content — viewers see '<script async src=.
- [social]: FIX (other): No live post content provided for review — the 'LIVE published post' field is empty.
- [stars_paid_media]: FIX (broken): Post shows raw Telegram widget embed script as plain text instead of rendering the embedded post or prov
- [telegram_channel]: DELETE (garbled): The post contains only a broken script tag with no readable content.

━━━━━━━━━━━━━━━━━━━━

🛡️ MAIN AUDIT (saare managers ek chhat ke neeche):
Managers: 4 is chhat ke neeche (auditor, process-audit, account-watcher, live-peek) — suggestion manager alag khada hai
Status: 4/4 theek

━━━━━━━━━━━━━━━━━━━━

💡 SUGGESTION MANAGER (13-brain independent reports, har 30 min naya focus):
Updated: 14:54 IST | Focus: BUG HUNT | Independent reports: 2/13 | Round: 160

### groq
**Sabse zyada broken work:** `stars_paid_media` – 81 errors, sabse bada failure hotspot.  
**Priority fixes (hands‑free only):**  
1. **Stars Paid Media API timeout wrapper** – add exponential back‑off & retry logic; log & skip only after 3 fails to stop the bomb cascade.  
2. **Printify queue throttler** – limit to 5 concurrent requests, add rate‑limit guard; prevents the 35 printify errors spilling over other cycles.  
3. **Social post duplicate‑check** – hash each outgoing post and store in Redis; drop if hash exists in last 30 min, cutting the 51 social errors.  
4. **Brain health watchdog** – auto‑restart any brain process that hits >50 errors in a cycle; ensures the 64 brain bombs don’t block other works.
### cohere

━━━━━━━━━━━━━━━━━━━━

🔔 PENDING MANUAL: 315 items (7 remind hone wale)
   • [setup] pinterest: setup/secret fail - refresh token missing - Pinterest auto-refresh nahi ho sakt
   • [setup] pinterest: setup/secret fail - dry-run executor fail (Pinterest design pin: Reconstructing
   • [setup] pinterest: setup/secret fail - execution failed: Client error '401 Unauthorized' for url '
   • [setup] pinterest: setup/secret fail - account watcher: published link dead/nahi khul raha (HTTP 4
   • [fix_order] [live:telegram_channel] Remove the post entirely and replace it with a proper, complete, h
   • [fix_order] [live:affiliate_deals] Replace embed code with properly rendered Telegram widget or extrac
   +309 more (/reminders)

━━━━━━━━━━━━━━━━━━━━

👉 TERA KAAM (ye bot fix nahi kar sakta — tumhe karna hai):
   ☝️ pinterest: setup/secret fail - refresh token missing - Pinterest auto-refresh nahi ho sakta
   ☝️ pinterest: setup/secret fail - dry-run executor fail (Pinterest design pin: Reconstructing molecular structures with AI - OpenAI): 
   ☝️ pinterest: setup/secret fail - execution failed: Client error '401 Unauthorized' for url 'https://api.pinterest.com/v5/boards'
For 
   ☝️ pinterest: setup/secret fail - account watcher: published link dead/nahi khul raha (HTTP 401): https://api.pinterest.com/v5/boards'
   ☝️ [pinterest] last post ka link dead/mismatch (HTTP 401) - post delete ya fix + repost karo
   ☝️ brain: setup/secret fail - cloudflare: HTTP 401
   ☝️ [x] last post ka link dead/mismatch (InvalidURL) - post delete ya fix + repost karo
   ☝️ PINTEREST_TOKEN EXPIRED (2026-12-10T18:34:00Z) - re-auth karo
   +5 more (/reminders)
