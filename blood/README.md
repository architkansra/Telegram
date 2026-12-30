# Blood hybrid rewrite

Incremental pure-Blood rewrite of the Telegram bot with a safe hybrid boundary: Blood owns verified pure logic, while the existing Python implementation remains the live adapter layer for network, AI, durable Git/state synchronization, publishing, media, and workflows.

Implemented in `telegram_core`:

- Telegram command parsing with malformed-input handling
- Proposal storage and one-time approval resolution
- Strict approve/reject, clip, and campaign callback parsing
- Credential assignment redaction
- Result classification and bounded retry decisions
- Scheduler due/overdue calculations and bounded backoff
- Daily state counters, result buckets, and update-offset selection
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
- Live-adapter policy gate: offline by default, live only with owner approval and credentials, Crypto/TLS denied
- Telegram URL allowlist, method validation, message limits, and response guards
- AI request validation, provider key checks, offline fallback, and bounded timeouts
- Publishing draft/live decisions, approval gates, and safe URL checks
- Normalized content duplicate detection and ready-slot slug/fingerprint guards
- Current 17-work catalog, owner-approval flags, effective intervals, and public-kind rules
- Key-expiry classification and action thresholds
- Posting new-day reset, failure/success recording, attempted keys, pointer, and last-post state

Verification from this directory:

```sh
/tmp/blood-toolchain/install/blood check
/tmp/blood-toolchain/install/blood lint
/tmp/blood-toolchain/install/blood test --engine vm
```

Current result: **57 tests passed**. No external Blood packages, FFI, callbacks, real credentials, or live publishing are used. The Python live adapters are preserved; no production connectivity is claimed by these offline tests. Full JSON/JSONL merge and Git sync, network/AI adapters, real executors, media pipelines, workflows, and SHA fingerprinting remain pending review/migration.

The recommended adapter ownership, security gates, and completion criteria are documented in `specs/006-blood-rewrite/adapter-security-plan.md`. The read-only Blood live adapter security findings are in `specs/006-blood-rewrite/blood-live-adapter-review.md`. The `tls.openssl` package-source blocker and required checklist are in `specs/006-blood-rewrite/openssl-ffi-checklist.md`.
