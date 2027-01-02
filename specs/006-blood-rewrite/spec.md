# Feature Specification: Blood hybrid rewrite

**Feature Branch**: `vibe/blood-rewrite-88dab2`

**Created**: 2026-12-30

**Status**: In progress

**Input**: User description: Recode the existing Telegram project using the installed `anomalyco/blood` skill and Blood language, using a safe hybrid boundary for live adapters.

## User Scenarios & Testing

### User Story 1 - Owner commands are parsed safely (Priority: P1)

Telegram owner commands must produce typed Blood commands, while malformed input must remain unknown rather than triggering an action.

**Independent Test**: Parse valid and malformed command strings with `blood test --engine vm`.

### User Story 2 - Approval callbacks fail closed (Priority: P1)

Only explicit approve/reject callbacks may resolve a pending proposal; unknown, malformed, and clip callbacks must not enter the general approval resolver. Clip and campaign callbacks must use their separate strict paths.

**Independent Test**: Verify callback parsing and one-time approval queue resolution.

### User Story 3 - Credentials are redacted (Priority: P1)

Credential assignments must not expose token, key, secret, password, cookie, or authorization values in rendered output.

**Independent Test**: Redact quoted and unquoted assignments while preserving unrelated text.

### User Story 4 - Result handling retains retry safeguards (Priority: P1)

Execution results must classify as posted, failed, or draft, and quota/rate-limit failures must not be retried.

**Independent Test**: Run result classification and retry tests.

### User Story 5 - Pipeline rules are ported without live side effects (Priority: P1)

Scheduler, state counters, research ranking, QA gates, warmup limits, publishing decisions, content bank rules, manager classification, campaign rules, state-guard helpers, errorbox checks, posting rules, and clipping rules must be available as offline-tested Blood logic.

**Independent Test**: Run the pure Blood module tests with dummy data.

### User Story 6 - Live adapters remain safe and explicit (Priority: P1)

The safe hybrid boundary keeps existing Python live adapters for network, AI, durable Git/state synchronization, publishing, media, and workflows. Blood does not claim production connectivity or replace those adapters without reviewed security and parity tests.

**Independent Test**: Run the existing Python regression suite and inspect the adapter boundary documentation.

## Requirements

### Functional Requirements

- **FR-001**: Implement a pure-Blood Telegram command parser.
- **FR-002**: Implement proposal storage and one-time approval resolution.
- **FR-003**: Implement strict approval, clip, and campaign callback parsing and credential redaction.
- **FR-004**: Implement result classification and bounded retry decisions.
- **FR-005**: Preserve the existing Python implementation during this incremental rewrite.
- **FR-006**: Keep the pure core standard-library-only; use pinned first-party packages and explicit FFI only in the approved `telegram_live` adapter package.
- **FR-007**: Port the pure scheduler, state, research, QA, warmup, publishing, content, manager, campaign, state-guard, errorbox, posting, and clipping rules.
- **FR-008**: Do not claim network, AI, durable persistence, executor, clipping, or workflow parity until those adapters are implemented and verified.
- **FR-009**: Keep Python live adapters until their Blood replacements are implemented and verified; do not claim parity from offline tests alone.
- **FR-010**: Enforce the step-1 adapter policy gate: offline by default, live only with owner approval and credentials, and Crypto/TLS denied.
- **FR-011**: Add the step-2 Telegram URL allowlist, method validation, message limits, and response guards without network access.
- **FR-012**: Add the step-3 AI request validation, provider key checks, offline fallback, and bounded timeout policy.
- **FR-013**: Add the step-4 publishing draft/live decisions, approval gates, and safe URL checks.
- **FR-014**: Add the step-5 normalized content duplicate and ready-slot slug/fingerprint guards without implementing unreviewed crypto.
- **FR-015**: Port the current 17-work catalog, owner-approval flags, effective interval rules, and public-kind checks.
- **FR-016**: Add key-expiry classification and action thresholds without live credential access.
- **FR-017**: Port posting new-day reset, failure/success recording, attempted keys, pointer, and last-post state without live side effects.
- **FR-018**: Add the real `telegram_live` HTTP/`tls.openssl` transport with pinned v0.0.27 dependencies, explicit FFI wiring, and a controlled `getMe` entrypoint; production publishing remains separately gated.
- **FR-019**: Add a mocked HTTP request/response adapter contract with Telegram HTTPS validation and no real transport.
- **FR-020**: Add Blood JSON and JSONL merge helpers with recursive objects, numeric counters/cooldowns/timestamps, manifest/keyed/event rules, 400-row event trimming, pure Git conflict-text validation, and fail-closed conflicts; actual Git subprocess synchronization remains a separate pending adapter step.
- **FR-021**: Verify the existing Python hybrid adapters with offline mocked/local tests and pure Blood Git decision helpers without claiming production connectivity or replacing live adapters without approval.
- **FR-022**: Port pure universal-video media helpers with an HTTPS host allowlist, yt-dlp command construction, and mocked metadata parsing; real media download/network execution remains separately gated.
- **FR-023**: Port pure source-capture helpers for clip ranges, direct social/direct-video URL parsing, and ready-video selection; live source capture/network retrieval remains separately gated.
- **FR-024**: Port pure AI adapter helpers for header sanitization, status cooldowns, daily budgets, and healthy rotation; live provider execution remains separately gated.
- **FR-025**: Port pure bounded resend/repost queue and consume-once state helpers; durable file persistence remains separately gated.
- **FR-026**: Port pure UTC key-expiry timestamp and in-memory expiry-map helpers; durable state-file writes remain separately gated.
- **FR-027**: Port pure message-route lane validation, bind/unbind/get, fallback destination, and fail-closed send decisions without network or state-file access.
- **FR-028**: Port pure alarm lifecycle, capacity, stop selectors, due-ring scheduling, and auto-stop transitions without audio, network, or state-file access.
- **FR-029**: Port pure campaign-update entry creation, pending filtering, and submitted transitions without JSONL writes or alarm delivery.
- **FR-030**: Port pure account-watch duplicate detection, publish-link filtering, HTTP status classification, and repost/problem decisions without network checks.
- **FR-031**: Port pure trend topic dedupe, cache validity, and bounded research-line formatting without provider network calls.
- **FR-032**: Port pure prospector banned-domain, seed-keyword, cursor, budget, score, and contact decisions without search, LLM, contact, or file writes.
- **FR-033**: Port pure reminder ensure/update, due-item, digest, mark-reminded, and done-lookup helpers without state-file writes.
- **FR-034**: Port pure watchdog heartbeat health, missed-run classification, queued probes, and resurrect guard decisions without GitHub dispatch or network calls.
- **FR-035**: Port pure live-manager text, delete-platform, suppression, and work-rotation decisions without fetch, LLM, delete, repair, or state writes.
- **FR-036**: Port pure suggestion focus rotation, market-fetch gating, cursor advancement, and bounded report text without LLM or file writes.
- **FR-037**: Port pure clip-team running-key guard, alternate-video filtering, and query selection without search, LLM, skill installation, or clipping execution.
- **FR-038**: Port pure settings typed override get/set, duplicate-free updates, and typed fallbacks without JSON file writes.
- **FR-039**: Port pure auditor overdue-work, manager freshness/status, frozen-checkout, and ledger-count helpers without file reads or error recording.
- **FR-040**: Port pure process-audit research/draft recovery, legacy fingerprint seeding, and duplicate-detail decisions without ledger or report writes.
- **FR-041**: Port pure errorbox recent-duplicate, missed-work, pace, auth-wall, and link-content decisions without ledger writes or network verification.
- **FR-042**: Port pure skill-loader document caps, total-budget loading, trained-prompt append, and evolved-name selection without skill file reads or cache writes.
- **FR-043**: Port pure LLM fenced-JSON and plain-text verdict parsing with issue truncation and fail-closed fallback.
- **FR-044**: Port pure clip-pipeline drawtext/hook, YouTube ID, Piped stream selection, and ready-manifest decisions without downloads or file checks.
- **FR-045**: Port shared ASCII tokenization for letters-only and alphanumeric words with minimum-length filtering.
- **FR-046**: Port pure web-radar query extraction, cache validity, and bounded public-context formatting without network fetches or cache writes.
- **FR-047**: Port pure executor tag, channel-CTA, RapidAPI item, and dev.to description helpers without platform API calls.
- **FR-048**: Port pure resume task counts, checkpoint heading selection/redaction, and adaptive code-fence formatting without repository collection or file writes.
- **FR-049**: Port pure campaign-compliance conflicts, caption extras/validation, checklist, and duration thresholds without ffprobe or file reads.
- **FR-050**: Port pure main-audit manager summary and umbrella report aggregation without manager execution or report commits.
- **FR-051**: Port pure posting approval text/callbacks, can-post decisions, quality URLs, success text, and rejection messages without Telegram or publishing effects.
- **FR-052**: Port pure master trend, engine, problem grouping, green-status, and manual-action helpers without state/report file I/O.
- **FR-053**: Port pure skill-discovery query normalization, candidate mapping, cache validity, and install-target decisions without network or npx execution.
- **FR-054**: Port pure LLM reasoning removal, harmony-prefix cleanup, scratchpad detection, and final-text fail-closed decisions without provider calls.
- **FR-055**: Port pure LLM consensus vote lists, majority, and sorted issue aggregation without model calls or debate execution.
- **FR-056**: Port pure clip manifest mark-posted/reject transitions and lexical safe-delete path validation without manifest writes or file deletion.
- **FR-057**: Port pure radar reverse-draft dedupe, limits, and optional age-cutoff selection without draft file reads or network fetches.
- **FR-058**: Port pure approval proposal summaries and resolution outcomes without executor or Telegram calls.
- **FR-059**: Port pure rewrite-candidate filtering, bounded menus, and election fallback without model calls.
- **FR-060**: Port pure staggered retry and remake decisions without Telegram, publishing, or durable queue writes.
- **FR-061**: Port pure executor Markdown-node and bounded tweet-splitting helpers without platform API calls.
- **FR-062**: Port pure rewrite vote parsing with bounded JSON picks, digit fallback, and invalid-vote rejection without model calls.
- **FR-063**: Port pure Anything-API title extraction and radar-line formatting without subprocess, cache, or network calls.
- **FR-064**: Port pure prospector HTML snippet and score/angle parsing without fetches, LLM calls, or state writes.
- **FR-065**: Port pure campaign-radar safe-name, rate, score, and eligibility decisions without fetches, keyboards, file writes, or Git commits.

## Success Criteria

### Measurable Outcomes

- **SC-001**: `blood check` and `blood lint` pass.
- **SC-002**: All current Blood tests pass with `blood test --engine native --offline` (198 tests).
- **SC-003**: The existing Python regression suite passes, including offline Git/state-sync and AI/publishing/media/workflow adapter tests.
- **SC-004**: The change is delivered through the existing focused draft pull request without merging PR #68.

## Assumptions

- The full Python-to-Blood migration is incremental; this feature records verified pure logic and a safe hybrid adapter boundary, not a claim of complete live migration.
- Offline tests use dummy data and no real Telegram or publishing credentials.
- The controlled live `getMe` call has not run because `TELEGRAM_BOT_TOKEN` is absent from the environment and dotenv configuration.
- Cryptographic fingerprinting remains pending security review.
