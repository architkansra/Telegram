# RESTORE — Importable / Unimportable Ledger

## Mistral (brain) — REMOVED (Round 114, 11 Dec 2026)
KYA: Mistral brain chain se poora removed (X jaisa). Reason: Mistral ne
free API tier band kar diya (Dec 2026) - free account key har call pe
HTTP 402 "You need a subscription" deti hai. Zero-cost rule ke against.
REMOVED: llm.py _mistral() + 8 call sites + 6 gates, config.MISTRAL_API_KEY,
bot.yml passthrough, master.py brains line, article.py dead MISTRAL_URL.
GitHub secret MISTRAL_API_KEY delete ho sakta hai (unused).
RECOVERY: Agar Mistral wapas free API de (console me "API is blocked"
ka message na aaye) to _mistral() wapas add karo - pattern kisi bhi
OpenAI-compatible brain jaisa (copy _sambanova block), URL
https://api.mistral.ai/v1/chat/completions, model mistral-small-latest.

## Importable (repo me durable hai)
- Poora bot code, workflows, docs — git history me
- `state/state.json` — pending proposals, update offset, chat_id, last_run schedule,
  next_action resume-point (har 30-min run ke baad repo me commit)
- `state/overrides.json` — Telegram se kiye gaye schedule/topic changes
- `harness/data/*.json` — staged screen/study evidence
- `JOURNEY.md` — durable resume log
- `drafts/<job>/` — approved outputs ka archive
- `articles/` — published articles ka record (`.gitignore` me hai par PR flow me
  live repo pe commit hota hai)

## Unimportable ledger (repo me NAHI aa sakta — kya/kyun/recovery)

| Cheez | Kyun nahi | Recovery |
|---|---|---|
| User ke platform passwords/OTP | Sirf user ke paas, secrets me bhi nahi dalte | User khud login karega |
| GitHub Actions secrets VALUES | GitHub API list/read nahi deta (403) | User: Settings > Secrets > Actions me dekh sakta hai; ya naya `gh secret set` |
| Telegram chat history (bot ke messages) | Telegram server pe, humara backup nahi | Pending proposals `state.json` me hain, isliye approval flow survive karta hai |
| Telegram update offset purani value | 24h purani updates Telegram drop karta hai | `state.json` ka `update_offset` latest hi rakho; chat_id se `/start` dobara |
| Telegraph access_token | Secret hai, public repo me leak hoga | `state/telegraph_token.json` gitignored hai; kho jaye to file delete karo — bot agli approval pe naya account bana lega |
| Bluesky/WordPress... app passwords | User se paste hote hain | User regenerate karke de, `gh secret set` |
| Mistral/GitHub PAT values | Secrets | PAT regenerate |
| X (Twitter) access | X API free tier band (Feb 2026, pay-per-use: $0.20/post with link) | Agar user credits khareede: `git show <sha>:state/x_oauth.json.enc` se token file wapas, works.py me X entry add, 6h interval — CHECKPOINT Round 106 |

## Restore drill (naya session / crash ke baad)
1. `git pull` → latest code + state
2. `CHECKPOINT.md` → context
3. `state/state.json` → `next_action`, `last_run`, pending proposals
4. `/tmp` wiped? Koi baat nahi — sab scripts repo me hain, stages cache-check karte
   hain (executor idempotent-ish: commit_draft 422 pe sha retry karta hai)
5. Missing sirf user-side cheezein hongi (upar wali table) — user se maango
