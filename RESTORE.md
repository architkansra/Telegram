# RESTORE — Importable / Unimportable Ledger

<!-- RESUME:AUTO:START -->
# Auto resume snapshot

Generated: 2026-12-27T14:59:26.275250+00:00

## Git

- Branch: `vibe/decepticon-full-reset-4b469f`
- HEAD: `978938f40554ce81c2fde78363d37ed5c7816802`
- Dirty: True
- Status: D  drafts/decepticon/2026-12-27-135740-clip-pipeline-setup-secret-fail-download-fail-77208401701315.md
 M state/errors.jsonl
 M state/messages.jsonl
 M state/state.json
- Recent commits: 978938f Merge remote-tracking branch 'origin/vibe/telegram-earning-bot-3c4ce3' into vibe/telegram-earning-bot-3c4ce3; 933e785 bot state update; be4a435 site update: state/campaign_radar/state.json; 1118e97 warmup state update; df8f8e3 Merge remote-tracking branch 'origin/vibe/telegram-earning-bot-3c4ce3' into vibe/telegram-earning-bot-3c4ce3

## Rules to apply

### AGENTS.md

```markdown
# AGENTS — Rulebook (fixed, har session follow karo)

## Session start (har naye session me pehle 3 kaam)
1. `RESTORE.md` single cross-sandbox entrypoint padh; repo root se
   `python3 resume.py` chalao (agar `gh` unavailable ho to `--offline`).
2. Snapshot me embedded rules, memory, tasks aur state apply karo;
   `CHECKPOINT.md` safety override aur `state/state.json.next_action` verify karo.
3. `git status` + latest commits dekh — repo ka real state hi source of truth hai,
   chat history NAHI

## Spec Kit mandatory coding rule
Har code, config, test, ya bot-workflow change me installed Spec Kit ka relevant
`/speckit-*` skill use karna mandatory hai. Feature ke liye
`/speckit-specify` → `/speckit-plan` → `/speckit-tasks` → `/speckit-implement` →
`/speckit-converge` use karo. Chhoti fix ke liye bhi lightweight spec + ordered
tasks record karo, phir implement aur converge karo; sirf code likhkar skip mat karo.
Ambiguity ya quality risk ho to `/speckit-clarify`, `/speckit-checklist`, aur
`/speckit-analyze` bhi use karo. Skill unavailable ho to pehle use install/enable
karo; user ki explicit exception ke bina Spec Kit skip mat karo.

## Cross-sandbox resume rule
Naye sandbox me purani chat copy-paste mat karo. `RESTORE.md` single entrypoint
hai; `python3 resume.py` repo ke git state, rules, memory, pending tasks, Spec Kit
artifacts, aur available open PRs scan karke fresh snapshot deta hai. Har session
end ya resume-relevant decision ke baad `python3 resume.py --write` chalao, diff
review karke snapshot commit/push karo. Repo khud se naye sandbox start nahi kar
sakta; entrypoint ko explicitly read/invoke karna zaroori hai. Auto merge, push,
approval, ya publishing mat karo.

## Root-cause chain rule
Koi bhi fix karne se pehle asli failure dekho (log/test/repro), guessed symptom fix
mat karo. Har fix ke baad wahi failing check dobara chalao.

## Mid-round backup rule
Session round ke beech mar sakta hai — 4 trigger points par commit + push:
1. Naya file/feature kaam kar raha hai (compile/smoke pass) → commit
2. Koi decision final hua (add/reject/replace) → commit
3. Research ka result nikla → commit
4. Session end, chahe adhoora ho → `[mid-round] WIP` commit + state me resume-point
5. Resume-relevant state change → `python3 resume.py --write` + snapshot commit

Commit prefix convention: normal work = plain message, adhoora = `[mid-round] ...`.

## Zero-loss rule
- `/tmp` me kuch bana jo valuable hai → turant repo me copy + commit
- Secrets KABHI code/state/PR me nahi — sirf GitHub Secrets ya `.env` (gitignored)
- Har naye data/API integration pe 5-sawaal sweep: repo me copy? commit? /tmp
  inventory? scripts committed? unimportable cheez RESTORE.md me?

## Import rule
Naya code likhne se pehle existing pattern dekho (executors.py, agents/base.py,
works.py) — same style, no comments, Hinglish user-facing errors.

## Bot design rules (break mat karna)
- Har naya work = `works.py` CATALOG entry + executor (ya exec_draft default)
- Har work ka Yes/No — koi work auto-run nahi hoga bina approval ke
  (exception: `requires_approval=False` report agent)
- Key missing ho to: Hinglish clear message + draft archive (kuch waste nahi)
- Naya executor: `config.*` key check → missing ho to `_key_missing()` message →
  hamesha `_archive()` se repo me backup
- ToS-safe hosting: sirf 30-min short runs, keep-alive loop kabhi nahi

## Verification rule
Commit se pehle: `python3 -m py_compile` (sab touched files) + smoke test
(jitna possible ho bina real keys ke — dummy env se executor dispatch verify hota hai).

```

### Spec Kit constitution

```markdown
# Telegram Earning Bot Constitution

## Core Principles

### I. Root-Cause and Minimal Change

Every fix MUST start with a concrete log, test, or reproduction of the failure. Changes MUST be the smallest correct change, follow existing repository patterns, and rerun the failing check after the fix. Unrelated user work MUST be preserved.

### II. Owner Approval and Fail-Closed Publishing

Every work that requires approval MUST retain its owner-controlled Yes/No gate. The bot MUST NOT auto-approve, publish, or trigger a real post without the required approval. Missing keys MUST produce a clear Hinglish message and preserve a draft archive. State synchronization MUST remain fail-closed and MUST NOT overwrite remote changes or bypass validation.

### III. Security and State Integrity

Secrets MUST remain only in GitHub Secrets or gitignored local configuration. Cookies, tokens, API keys, private keys, and credential values MUST NOT appear in code, state, tests, commits, or pull requests. State files MUST remain valid, and test-generated state changes MUST be restored before staging.

### IV. Verification and Reviewable Delivery

Touched Python files MUST pass compilation, and offline smoke or unit tests MUST run without real credentials. Relevant regression tests and the full suite MUST pass before delivery. Changes MUST be reviewable through a focused branch and pull request; merging MUST require explicit user approval.

### V. Simplicity and Compatibility

New work MUST reuse the existing agents, executors, state stores, and test conventions. Dependencies MUST NOT be added unless the repository already uses them or guidance requires them. Scheduled execution MUST remain short, bounded, and ToS-safe, with no unnecessary keep-alive or public exposure.

### VI. Spec Kit Mandatory Workflow

Every coding task MUST use the installed Spec Kit skills for specification, planning, ordered tasks, implementation, and convergence. A small fix MUST still record a lightweight specification and tasks before implementation; skipping Spec Kit entirely requires an explicit user exception. Ambiguous or high-risk work MUST also use the appropriate clarification, checklist, or analysis skill. The constitution and `AGENTS.md` rules MUST be applied during planning and review.

### VII. Cross-Sandbox Resume

Every new sandbox MUST use `RESTORE.md` as its single entrypoint and run `python3 resume.py` before acting. The scanner MUST refresh the snapshot with `--write` at session end or after resume-relevant changes, and the snapshot MUST be committed when those changes are delivered. A repository MUST NOT be described as automatically starting a sandbox; explicit entrypoint invocation is required. Automatic merge, push, approval, and publishing remain prohibited.

## Repository-Specific Guardrails

New works MUST be registered through `works.py` and their executor path. State conflict handling MUST use the validated `state_guard.py` flow rather than historical overwrite or conflict-scrubbing shortcuts. Offline verification MUST NOT dispatch real publishing workflows or claim a live Instagram or YouTube post without evidence.

## Development Workflow

Each session MUST inspect `CHECKPOINT.md`, `state/state.json`, git status, and recent commits before acting. Work MUST use focused `vibe/` branches, exact-path staging, and reviewable commits. Verification MUST include `python3 -m py_compile` for touched files and `python3 -m unittest discover -s tests` when the suite is relevant.

## Governance

Amendments MUST have user approval, a documented rationale, and semantic-version updates. Pull requests MUST review compliance with these principles and `AGENTS.md`; this constitution guides Spec Kit planning and MUST NOT weaken the repository rulebook or explicit safety instructions.

**Version**: 1.2.0 | **Ratified**: 2026-12-25 | **Last Amended**: 2026-12-25

```

## Checkpoint safety and memory index

> **SAFETY OVERRIDE — state sync:** Ab state commit sirf `state_guard.py` ke fail-closed `validate_tree()` + `sync()` se hoga. Neeche ke purane `autostash`, `-X ours`, `checkout --theirs`, aur scrub/base64 instructions historical hain; unhe follow mat karna. Invalid JSON, JSONL, ya conflict markers mile to commit/push refuse hoga.


Sections: ## R291–R299 CLIP FACTORY end-to-end fix (2026-12-18/19) — join→content→post chain khula; ## R250 PINTEREST policy-compliant (2026-12-16) — owner-approval gate; ## R249 (2026-12-16) — nostr/mastodon zero-post root cause FIXED; ## R248 ANYTHING-API wired (2026-12-15) — goodnight000/api-anything, reads-only; ## R247 SENTINEL (2026-12-15, latest commit) — God-Eye error-hunter LIVE; ## >>> SESSION HANDOFF (2026-12-15, ~11:00 UTC) - NAYA SESSION YAHI SE SHURU KARE <<<; ## Project kya hai; ## User ke non-negotiable rules; ## Build history (kya hua, kyu); ## Current capability snapshot; ## Pending (exact next actions); ## GIT lessons (dobarra na bhoolein); ## Round: 3 Automation Upgrades (user "karo" approval); ## Round: RapidAPI ZERO-CLICK executor (user YES); ## Round: Groq Central AI Brain (user done + "make it everything"); ## Round: TREND RADAR research team (user "karo + best research team"); ## Round: A-to-Z research flow (user: "har ek new work me pehle research"); ## Round: AI Manager — auto-Yes + auto-post (user: "yes karke hi uthe, bas humko dikha de kya post kiya"); ## Round: Live verify + Groq model fix (root-cause chain); ## Round: Manager parse fix (gpt-oss reasoning model); ## Round: LIVE verification complete — full AI Manager pipeline real internet pe chala; ## Round: Multi-brain upgrade (user: "or better brain dhundo"); ## Round: Gemini = MAIN brain + 6-key rotation (user: 6 alag accounts ki keys); ## Round: Third brain — NVIDIA NIM last resort (user: "tisra backup last option"); ## Round: Multi-key rotation removed (user: "gemini multi keys ka remove kardo"); ## Round: Smartness-ranked brain order + dead model replace (root-cause chain); ## Round: Marketing wiring — promo footer (user: "public tak pohnchega kaise?"); ## Round: Marketing round 2 — SEO + README public marketing; ## Round: Hashnode wired as 20th work (user ne Hashnode account + token banaya); ## Round: Hashnode key live + NVIDIA timeout diagnosis (live-run evidence); ## Round: Run-failure hardening — polling network blip; ## Round: NVIDIA ReadTimeout diagnosis complete; ## Round: Keys audit + wordpress catalog metadata fix; ## Round: Pinterest wiring (21st work) — token approval pending; ## Round: PINTEREST_TOKEN added (24h trial token); ## Round: X (Twitter) drop — research verdict; ## Round: Post Manager (second confirmation) — user request; ## Round: CEO layer (full-power final fix) — user request; ## Round: Joint Council layer (teeno leaders ka merged review) — user request; ## Round: Card elimination (user: "ye na aaye, bot khud hi post karega")

## Current state

- Resume next action: Review uncommitted changes before continuing; preserve unrelated user work.
- Recorded next_action: Read CHECKPOINT.md pending section
- Last run: {"report": 1797733484.4035747, "social": 1798377077.1381032, "article": 1798377165.1007428, "devto": 1798369444.81549, "bluesky": 1798369444.81549, "hashnode": 1798370102.942162, "mastodon": 1798373581.8755271, "nostr": 1798380273.048677, "pinterest": 1798381007.6016996, "medium": 1798381007.6016996, "telegram_channel": 1798370102.942162, "affiliate_deals": 1798370102.942162, "telegraph": 1798373581.8755271, "stars_paid_media": 1798374241.0445983, "wordpress": 1798349344.0963023, "buttondown": 1798349344.0963023, "star_subscriptions": 1798342362.0475028, "suggested_posts": 1797632563.9139946, "ads_revenue": 1797632563.9139946, "teepublic": 1798342362.0475028, "itchio": 1798349344.0963023, "apify": 1797635381.6259906, "rapidapi": 1797635381.6259906, "github_sponsors": 1797635381.6259906, "mini_app": 1797635381.6259906}
- Retry after: {"nostr": 1798380536.8807578, "telegraph": 1798348328.7807722, "stars_paid_media": 1798213378.7358007, "bluesky": 1798216422.0201545, "telegram_channel": 1798257903.694978, "hashnode": 1798294955.276434, "affiliate_deals": 1798295375.2897444, "mastodon": 1798356312.0978386}
- Pending proposals: []

## Tasks and pending work

- Manual tasks: {"total": 44, "open": 17, "items": [{"id": "setup:clip_pipeline:download fail (7720840170131524878): -dlp/yt-dlp#impersonati", "title": "clip_pipeline: setup/secret fail - download fail (7720840170131524878): -dlp/yt-dlp#impersonation  for information on installing the re", "category": "setup", "since": "2026-12-20T10:10:27Z", "status": "open"}, {"id": "user:e3766f236564", "title": "[live:telegram_channel] Replace embed code with the actual Telegram post text/media from saanchitagents/73, or delete if content cannot be retrieved.", "category": "fix_order", "since": "2026-12-18T16:30:28Z", "status": "open"}, {"id": "user:515e3bdd1d0c", "title": "[live:telegraph] Complete the sentence and ensure the post ends with a coherent concluding statement.", "category": "fix_order", "since": "2026-12-18T16:30:22Z", "status": "open"}, {"id": "user:dd0ea557d188", "title": "[live:github_sponsors] Complete step 5 and any following sections; ensure post has proper ending", "category": "fix_order", "since": "2026-12-17T22:39:33Z", "status": "open"}, {"id": "user:111fe89605ad", "title": "[live:ads_revenue] Remove the post entirely and replace it with a complete, original article if needed.", "category": "fix_order", "since": "2026-12-17T22:38:27Z", "status": "open"}, {"id": "user:e034e9b612c8", "title": "[live:stars_paid_media] Replace the garbled content with a clear, human-written message relevant to the campaign topic.", "category": "fix_order", "since": "2026-12-17T22:34:01Z", "status": "open"}, {"id": "user:1beb38dad869", "title": "[live:star_subscriptions] Re-publish with actual Telegram post content rendered, not raw embed script", "category": "fix_order", "since": "2026-12-17T22:33:51Z", "status": "open"}, {"id": "user:58dd900ef551", "title": "[devto] last post ka link dead/mismatch (HTTP 404) - post delete ya fix + repost karo", "category": "other", "since": "2026-12-17T22:33:37Z", "status": "open"}, {"id": "user:2803c84caba3", "title": "[live:suggested_posts] delete this post immediately as it duplicates content already published elsewhere in the system", "category": "fix_order", "since": "2026-12-17T18:23:53Z", "status": "open"}, {"id": "user:9a955c98630e", "title": "mastodon: setup/secret fail - secrets missing: MASTODON_TOKEN", "category": "setup", "since": "2026-12-15T13:05:12Z", "status": "open"}, {"id": "user:097d8d53381b", "title": "medium: setup/secret fail - secrets missing: MEDIUM_TOKEN", "category": "setup", "since": "2026-12-15T11:10:25Z", "status": "open"}, {"id": "key:medium:MEDIUM_TOKEN", "title": "medium: secret MEDIUM_TOKEN missing - add karo", "category": "key", "since": "2026-12-13T00:32:50Z", "status": "open"}, {"id": "expiry:PINTEREST_TOKEN", "title": "PINTEREST_TOKEN EXPIRED (2026-12-10T18:34:00Z) - re-auth karo", "category": "expiry", "since": "2026-12-11T23:07:59Z", "status": "open"}, {"id": "channel_dp", "title": "Telegram channel ki DP banao/set karo", "category": "other", "since": "2026-12-11T23:07:59Z", "status": "open"}, {"id": "subscriber_unlock", "title": "Channel subscriber-unlock monetization setup", "category": "monetization", "since": "2026-12-11T23:07:59Z", "status": "open"}, {"id": "promotion", "title": "Channel/site promotion karo (audience badhao)", "category": "monetization", "since": "2026-12-11T22:14:57Z", "status": "open"}, {"id": "user:ea273f4e5b4f", "title": "[pinterest] last post ka link dead/mismatch (HTTP 401) - post delete ya fix + repost karo", "category": "other", "since": "2026-12-11T09:16:06Z", "status": "open"}]}
- Posting: {"pending_approval": {"id": "clip-f9144a70e8", "campaign_key": "b0614c84-a926-4237-bf28-6ba7f768d436", "campaign": "Reach", "approved": false, "created_at": "2026-12-27T02:26:28.740905+05:30", "card_sent": true, "clip": {"video_id": "7722253294973865229", "url": "https://www.tiktok.com/@lacy/video/7722253294973865229", "status": "ready_to_post"}}, "pending_yt": false, "pending_ig": false, "failed_campaigns": [{"key": "d19077f3-1249-4292-8cd8-efd0a01542bd", "brand": "Global Southing Podcast", "reason": "clip ready nahi tha"}, {"key": "222867c0-d182-4a4a-bfc9-9d30c13b3079", "brand": "Clip Farm", "reason": "clip ready nahi tha"}, {"key": "d193a618-beb1-4add-867d-f458979e9f14", "brand": "The Clip Ship", "reason": "clip ready nahi tha"}, {"key": "aa0b3e29-0080-42c8-9e0d-a1cce1d3a738", "brand": "Clipping Culture", "reason": "clip ready nahi tha"}, {"key": "2b32d783-7b45-40ac-b7aa-127f000e09fa", "brand": "Clipping Culture", "reason": "clip ready nahi tha"}, {"key": "97fc912b-9c74-4b32-91cf-6e944f87f878", "brand": "Eclipse", "reason": "clip ready nahi tha"}, {"key": "2f60ac08-22f0-4143-ac1d-6c63083eb2d0", "brand": "Clip Farm", "reason": "clip ready nahi tha"}], "posted_today": [], "last_post_at": ""}
- Spec Kit: {"constitution_version": "1.2.0", "feature_pointer": "", "features": [{"directory": "specs/001-cross-sandbox-resume", "spec": true, "plan": true, "tasks_total": 10, "tasks_done": 10}, {"directory": "specs/002-decepticon-commander", "spec": true, "plan": true, "tasks_total": 9, "tasks_done": 9}, {"directory": "specs/003-decepticon-self-fix", "spec": true, "plan": true, "tasks_total": 8, "tasks_done": 8}, {"directory": "specs/004-state-sync-campaign-poster", "spec": true, "plan": true, "tasks_total": 6, "tasks_done": 6}, {"directory": "specs/005-decepticon-shell-patch", "spec": true, "plan": true, "tasks_total": 5, "tasks_done": 5}]}
- Open PRs: {"available": true, "items": [{"number": 54, "title": "Fix clip source reliability and campaign fairness", "isDraft": true, "headRefName": "vibe/clip-source-reliability-697c37", "url": "https://github.com/architkansra/Telegram/pull/54"}, {"number": 19, "title": "Add durable resume setting conventions", "isDraft": true, "headRefName": "vibe/durable-resume-1d32ba", "url": "https://github.com/architkansra/Telegram/pull/19"}, {"number": 18, "title": "Use official YouTube Data API for source metadata", "isDraft": true, "headRefName": "vibe/youtube-data-api-1d32ba", "url": "https://github.com/architkansra/Telegram/pull/18"}, {"number": 15, "title": "Remove suggestion manager and suggestions lane", "isDraft": true, "headRefName": "vibe/remove-suggestions-1d32ba", "url": "https://github.com/architkansra/Telegram/pull/15"}, {"number": 13, "title": "Fix brain daily budget and offline failure cooldowns", "isDraft": true, "headRefName": "vibe/fix-brain-budget-1d32ba", "url": "https://github.com/architkansra/Telegram/pull/13"}, {"number": 4, "title": "merge: reconcile main with default state", "isDraft": true, "headRefName": "vibe/reconcile-main-default-39134a", "url": "https://github.com/architkansra/Telegram/pull/4"}]}

## Resume instructions

1. Apply the rules above and verify the current branch/HEAD before editing.
2. If this sandbox is on another branch, fetch/checkout the relevant branch first; never merge or push automatically.
3. Continue from `next_action`, pending proposals, manual tasks, and Spec Kit tasks above.
4. Owner approval and state validation remain mandatory; do not auto-approve or publish.
5. At session end run `python3 resume.py --write`, review the diff, and commit only resume-related changes.

<!-- RESUME:AUTO:END -->

## Cross-sandbox resume (single entrypoint)

Naye sandbox me purani chat copy-paste mat karo. Pehle ye file padho, phir repo
root se `python3 resume.py` chalao. Ye git state, rules, memory, pending tasks,
Spec Kit artifacts, aur available open PRs ka fresh snapshot deta hai; `gh`
unavailable ho to `python3 resume.py --offline` use karo.

Snapshot me current branch/HEAD verify karke relevant branch checkout karo, phir
`next_action` aur pending tasks se continue karo. Auto merge, push, approval, ya
publishing mat karo. Har session end ya resume-relevant change ke baad
`python3 resume.py --write` chalao, diff review karke snapshot commit/push karo.
Repo khud se naye sandbox start nahi kar sakta; entrypoint explicitly read/invoke
karna zaroori hai.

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
1. Is `RESTORE.md` ko single entrypoint ke roop me padho; phir `python3 resume.py`
   chalao (offline ke liye `--offline`).
2. Snapshot me rules/memory/tasks apply karo; relevant branch checkout karke
   `next_action`, pending proposals, aur owner approvals verify karo.
3. `/tmp` wiped? Koi baat nahi — scripts repo me hain; missing user-side secrets
   sirf upar wali table ke recovery path se maango.
4. Session end par `python3 resume.py --write` refresh karo; auto merge/push/publish
   mat karo.
