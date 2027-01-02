# Blood hybrid rewrite

Incremental pure-Blood rewrite of the Telegram bot with a safe hybrid boundary: Blood owns verified pure logic, while the existing Python implementation remains the live adapter layer for network, AI, durable Git/state synchronization, publishing, media, and workflows.

Implemented in `telegram_core` and `telegram_live`:

- Telegram command parsing with malformed-input handling
- Proposal storage and one-time approval resolution
- Strict approve/reject, clip, and campaign callback parsing
- Credential assignment redaction
- Result classification and bounded retry decisions
- Scheduler due/overdue calculations and bounded backoff
- Daily state counters, result buckets, and update-offset selection
- Bounded resend/repost queues and consume-once state helpers
- UTC key-expiry timestamps and pure in-memory expiry map updates
- Message-route lane validation, bind/unbind/get, fallback routing, and fail-closed send decisions
- Pure alarm raise/update, capacity, stop selectors, due rings, and 120-minute auto-stop transitions
- Campaign-update entry creation, pending filtering, and submitted ledger transitions
- Account-watch duplicate fingerprints, publish-link filtering, HTTP status classification, and repost decisions
- Trend topic dedupe, six-hour cache validity, and bounded research-line formatting
- Prospector banned-domain, seed-keyword, cursor, budget, score, and contact decisions
- Reminder ensure/update, due items, digest gating, mark-reminded, and done lookup helpers
- Watchdog heartbeat health, missed-run classification, queued probes, and resurrect guard decisions
- Live-manager text excerpts, delete-platform eligibility, repeat-flag suppression, and bounded work rotation
- Suggestion focus rotation, market-fetch gating, cursor advancement, and bounded report text
- Clip-team running-key guard, alternate-video filtering, and query selection
- Settings typed override get/set, duplicate-free updates, and typed fallbacks
- Auditor overdue-work selection, manager freshness/status, frozen-checkout guard, and ledger counts
- Process-audit research/draft recovery, legacy fingerprint seeding, and duplicate-detail decisions
- Errorbox recent-duplicate windows, missed-work/pace decisions, auth-wall handling, and link-content classification
- Skill-loader document budgets, trained-prompt append, and evolved-name selection
- LLM fenced-JSON/plain-text verdict parsing with issue truncation
- Clip-pipeline drawtext/hook, YouTube ID, Piped stream, and ready-manifest helpers
- Shared ASCII tokenization, web-radar query/context formatting, executor tag/CTA/text helpers, and resume task/fence helpers
- Campaign-compliance caption/conflict/checklist/duration decisions, main-audit aggregation, and posting approval/result helpers
- Master trend/engine/problem/report helpers, skill-discovery query/candidate/install decisions, and LLM reasoning/scratchpad cleanup
- LLM consensus tally/issues, clip manifest transitions and safe-delete paths, and radar draft-topic selection
- Approval proposal summaries/resolution outcomes, rewrite-candidate filtering/menu/election fallback, and staggered retry/remake decisions
- Executor Markdown nodes, bounded tweet splitting, and rewrite vote parsing
- Anything-API title/radar-line helpers, prospector HTML snippet/score-text parsing, and campaign-radar safe-name/rate/score/eligibility decisions
- Multi-source topic ranking and 24-hour topic blocks
- Hard QA gates and promo-footer duplicate protection
- Warmup deadline, queue, bank, and pause rules
- Missing-key, archive, and executor-registry decisions
- Content slugs, bank eligibility, and manager classification
- Campaign window and join rules
- State conflict markers and restricted merge helper rules
- Errorbox cooldown, missed-work, diagnoses, and platform-link checks
- Posting availability, 90-minute gap, round-robin, and ready-ratio rules
- Clipping source, cookie-failure, slug, file, and manifest-readiness rules
- Universal public-video URL allowlist, yt-dlp command construction, and mocked metadata parsing
- Source clip-range parsing, direct social/direct-video URL parsing, and ready-video selection
- Live-adapter policy gate: offline by default, live only with owner approval and credentials, Crypto/TLS denied
- Telegram URL allowlist, method validation, message limits, and response guards
- AI request validation, provider key checks, offline fallback, and bounded timeouts
- AI header sanitization, status cooldowns, daily budgets, and healthy brain rotation
- Publishing draft/live decisions, approval gates, and safe URL checks
- Normalized content duplicate detection and ready-slot slug/fingerprint guards
- Current 17-work catalog, owner-approval flags, effective intervals, and public-kind rules
- Key-expiry classification and action thresholds
- Posting new-day reset, failure/success recording, attempted keys, pointer, and last-post state
- Real `telegram_live` HTTP/`tls.openssl` transport with pinned v0.0.27 dependencies and controlled `getMe` entrypoint
- Mocked HTTP request validation and injectable transport contract
- JSON value merge with recursive objects, numeric counters/cooldowns/timestamps, list/campaign rules, and fail-closed conflicts
- JSONL manifest, keyed-row, event-prefix merge, and 400-row event trimming
- Pure Git conflict-text validation and mocked base/local/remote JSON/JSONL merge helpers

Verification from this directory:

```sh
/tmp/blood-toolchain/blood check
/tmp/blood-toolchain/blood lint
/tmp/blood-toolchain/blood test --engine native --offline
```

Current result: **198 native tests passed** offline; lint has **0 findings**. Python regression tests also pass **172/172**, including **22 Git/state-sync** and **47 AI/publishing/media/workflow adapter** tests. `blood/package.lock` pins six first-party v0.0.27 dependencies. Upstream OpenSSL tests also passed **16/16**. The real transport and missing-token path (`exit=2`) are verified; no live `getMe` was performed because `TELEGRAM_BOT_TOKEN` is absent. Python live adapters are preserved; actual Blood Git subprocess synchronization, remaining live adapter replacements, controlled live `getMe`, and production approval remain pending.

Live entrypoint: `blood run telegram_live.main`. It reads `TELEGRAM_BOT_TOKEN` from the environment, never prints it, and performs only `getMe`.

The recommended adapter ownership, security gates, and completion criteria are documented in `specs/006-blood-rewrite/adapter-security-plan.md`. Offline adapter evidence is recorded in `specs/006-blood-rewrite/adapter-verification.md`. The read-only Blood live adapter security findings are in `specs/006-blood-rewrite/blood-live-adapter-review.md`. The OpenSSL/FFI review, locked dependency provenance, and remaining live-call gate are in `specs/006-blood-rewrite/openssl-ffi-checklist.md` and `blood/package.lock`.
