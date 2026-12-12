📊 MASTER REPORT — 12 Dec 2026, 14:26 IST (har 30 min) | build 42ecb4f

━━━━━━━━━━━━━━━━━━━━

🤖 Bot: ALIVE (2 min pehle run)
⚙️ Last Actions: in_progress, 33 min pehle
🔁 Runs 24h: 2 ok / 0 fail / 27 cancel (24h) - ℹ️ cancels = 50-min timeout restarts (poke cycle, normal)
⏳ Queued: 2
📄 Pages: live (HTTP 200) https://architkansra.github.io/Telegram/
📦 Last commit: 0 min pehle
📊 Aaj: posted 4 / failed 0 / draft 0 (planned ~48.1)
💰 Earnings: gumroad: 0, buttondown_subs: 0, printify: 0
✅ Approvals pending: 0
🧠 Brain 24h: 🔴 100 fail - 🔴 content ruk sakta hai
🧠 Brains: NVIDIA ✅ | Gemini ✅ | Groq ✅ | OpenRouter ✅ | Cloudflare 🧊 | SambaNova 🧊 | Cohere 🧊 | Z.ai ✅ | DeepSeek 🧊 | Jina 🧊 | Ollama 🧊 | Plugsky ✅ | GitHub 🧊 (🧊 cooldown: Cloudflare, SambaNova, Cohere, DeepSeek, Jina, Ollama, GitHub)
⚖️ Pace overrides: 1 works slowed (manager autofix)
⏰ Missed: wordpress (14h)
🔑 Tokens: 🔴 PINTEREST_TOKEN EXPIRED
📣 Channel: 2 members
📧 Newsletter: 0 subscribers
🧯 Error budget (24h): 400 errors (brain x100, auditor x83, stars_paid_media x36) - auto-heal/repost cycle me

━━━━━━━━━━━━━━━━━━━━

🕵️ AUDITOR: 19🟢 0⚠️ 0🔴 managers
   🔴 watchdog report 33 min purani - 15-min cycle miss ho raha hai
   ⚠️ pending manual kaam: 80 (/reminders se list)
   ⚠️ overdue works: wordpress (14h)
   ⚠️ escalations pending (human/manual): stars_paid_media x20, affiliate_deals x20, auditor x20, suggestion_manager x20, expiry x16, brain x12

━━━━━━━━━━━━━━━━━━━━

🧑‍💼 MANAGERS (1 works me dikkat, 1 theek):
   🔴 wordpress (5/day): 0✓/0✗, 14h se run nahi
   🟢 Theek: bluesky (6/day)
   🔗 bluesky (6/day): 1✓ - https://bsky.app/profile/saanchitkannsra.bsky.social/post/3n4henznyoq2

━━━━━━━━━━━━━━━━━━━━

💣 BOMBS 24h: 60 total - brain x16, auditor x12, pages x4
   events: manager_escalate x199, pace_override_stale x1

━━━━━━━━━━━━━━━━━━━━

🔬 PROCESS AUDIT (research→draft→dupe→QA, har post pe mandatory):
Score: 1/5 works full process follow kar rahe hain
Violations: 4 aaj

━━━━━━━━━━━━━━━━━━━━

👁️ ACCOUNT WATCHER (har account ka error/duplicate nazar):
Accounts: 3 checked
Issues: 0 aaj (delete/fix-repost reminders pending_manual me add)

━━━━━━━━━━━━━━━━━━━━

🔭 LIVE PEEK (web se live post ka brain-verdict):
Works: 2 total (round-robin, har work ~2 ghante me peek hota hai)
Orders: 0 fix/delete (bombs + reminders me bhi gaye)

━━━━━━━━━━━━━━━━━━━━

🛡️ MAIN AUDIT (saare managers ek chhat ke neeche):
Managers: 4 is chhat ke neeche (auditor, process-audit, account-watcher, live-peek) — suggestion manager alag khada hai
Status: 4/4 theek

━━━━━━━━━━━━━━━━━━━━

💡 SUGGESTION MANAGER (13-brain independent reports, har 30 min naya focus):
Updated: 14:26 IST | Focus: HEAD-TO-TOE SYSTEM SCAN | Independent reports: 5/13 | Round: 176

### gemini
**Most Broken Right Now:**
Brain (16 bombs) aur Auditor (14 bombs) exception loop mein phanse hain, jisse evaluation stage choke ho rahi hai aur 25 ticks mein 21 works ke samne sirf 3 posts live hue.
**Top 4 Hands-Free Fixes (Priority Order):**
1. **Brain Crash Isolation:** Brain evaluation parser me hard try-catch + lightweight deterministic fallback rule lagao taaki LLM output parse fail hone par tick drop na ho aur 16 brain bombs khatam hon.
2. **Auditor Circuit Breaker:** Auditor aur audit_process ko async background worker banao with 5-second hard timeout taaki audit crashes posting cadence (3/21 throughput) ko block na karein.
3. **Auto-Replenish Draft Pipeline:** Jab draft count < 2 ho, system autonomously background pre-generation tick trigger kare taaki `no_draft` aur platform stalls bina manual trigger ke solve ho sakein.
4. **Platform Bomb Auto-Backoff:** DevTo, Hashnode, aur

━━━━━━━━━━━━━━━━━━━━

🔔 PENDING MANUAL: 80 items (0 remind hone wale)
   • [expiry] PINTEREST_TOKEN EXPIRED (2026-12-10T18:34:00Z) - re-auth karo
   • [other] Telegram channel ki DP banao/set karo
   • [monetization] Channel subscriber-unlock monetization setup
   • [monetization] Channel/site promotion karo (audience badhao)
   • [fix_order] [live:bluesky] Remove the post from the live feed.
   • [fix_order] [live:devto] Remove the incomplete post and replace it with a fully written, properly sour
   +74 more (/reminders)

━━━━━━━━━━━━━━━━━━━━

👉 TERA KAAM (ye bot fix nahi kar sakta — tumhe karna hai):
   ☝️ PINTEREST_TOKEN EXPIRED (2026-12-10T18:34:00Z) - re-auth karo
   ☝️ Telegram channel ki DP banao/set karo
   ☝️ Channel subscriber-unlock monetization setup
   ☝️ Channel/site promotion karo (audience badhao)
   ☝️ pinterest: setup/secret fail - refresh token missing - Pinterest auto-refresh nahi ho sakta
   ☝️ pinterest: setup/secret fail - account watcher: published link dead/nahi khul raha (HTTP 401): https://api.pinterest.com/v5/boards'
   ☝️ [pinterest] last post ka link dead/mismatch (HTTP 401) - post delete ya fix + repost karo
