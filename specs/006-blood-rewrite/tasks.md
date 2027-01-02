---
description: "Ordered tasks for the incremental Blood hybrid rewrite"
---

# Tasks: Blood hybrid rewrite

**Input**: `spec.md` and `plan.md`

## Phase 1: Verified pure core and pipeline

- [x] T001 Create the Blood workspace and `telegram_core` package
- [x] T002 Implement Telegram command parsing and malformed-input handling
- [x] T003 Implement proposal queue, strict callbacks, redaction, and result/retry rules
- [x] T004 Implement scheduler, state, research, QA, warmup, publishing, content, manager, and campaign pure logic
- [x] T005 Implement state-guard helpers, errorbox checks, posting rules, and clipping pure logic
- [x] T006 Run `blood check`, `blood lint`, and native offline tests (65 passing)

## Phase 2: Safe hybrid completion

- [x] T007 Finalize the recommended adapter/security plan
- [x] T008 Keep and verify full JSON/JSONL merge and Git synchronization in the reviewed Python adapter layer (offline/local verification; see `adapter-verification.md`)
- [x] T009 Keep and verify Telegram network, AI, publishing, and media adapters in the Python hybrid layer (offline/mocked verification; production remains gated)
- [x] T010 Complete adapter-specific offline security and parity reviews
- [x] T011 Run Python regression tests and Blood tests together before replacing any Python implementation
- [ ] T012 Review the complete diff and update the existing draft pull request
- [x] T013 Complete the read-only Blood HTTP/TLS/FFI security review
- [x] T014 Obtain explicit approval for the `tls.openssl` step-by-step review/implementation path (production approval remains separate)
- [x] T015 Add and verify the step-1 live-adapter policy gate
- [x] T016 Add and verify the step-2 Telegram URL/request validation contract
- [x] T017 Add and verify the step-3 AI request validation and timeout policy
- [x] T018 Add and verify the step-4 publishing approval and payload guard
- [x] T019 Add and verify the step-5 content duplicate guard
- [x] T020 Port and verify the 17-work catalog and scheduling rules
- [x] T021 Add and verify key-expiry classification
- [x] T022 Port and verify posting state transitions (57 passing)
- [ ] T023 Complete the next adapter-specific implementation step only after its approval gate
- [x] T024 Attempt the read-only `tls.openssl` dry-run and record the package-source 403 blocker
- [x] T025 Restore source access through `gh` and review the exact v0.0.27 OpenSSL package/shim
- [x] T026 Run upstream offline native OpenSSL mocked tests (16 passing)
- [x] T027 Install approved OpenSSL development headers and Clang/LLD
- [x] T028 Pin exact v0.0.27 dependencies in `blood/package.lock` and verify the offline OpenSSL scaffold
- [ ] T029 Obtain separate production approval and target-environment security review
- [x] T030 Add and verify the mocked HTTP request/response adapter contract
- [x] T031 Implement the real Blood HTTP transport and controlled `getMe` entrypoint
- [ ] T032 Run controlled live `getMe` after a secure `TELEGRAM_BOT_TOKEN` is configured
- [x] T033 Add and verify the Blood JSON value merge subset (65 passing)
- [ ] T034 Complete full JSONL/manifest merge and Git synchronization in Blood
- [x] T035 Add and verify pure Blood JSONL/manifest/event merge, 400-row trimming, and mocked Git conflict-text helpers (78 passing); actual Git subprocess synchronization remains T034
- [x] T036 Add pure Blood Git retry/merge/path helpers and record offline Python adapter verification (79 passing); live replacement and production gates remain
- [x] T037 Port pure universal-video URL/command/metadata helpers with fail-closed HTTPS validation (81 passing); real media execution remains gated
- [x] T038 Port pure source-clip/direct-URL/ready-video helpers (85 passing); live source capture remains gated
- [x] T039 Port pure AI header/cooldown/budget/rotation helpers (87 passing); live provider execution remains gated
- [x] T040 Port pure bounded state queue and consume-once helpers (89 passing); durable persistence remains gated
- [x] T041 Port pure UTC expiry timestamp and in-memory expiry-map helpers (91 passing); state-file writes remain gated
- [x] T042 Port pure message-route bindings, fallback routing, and send decisions (94 passing); network delivery remains gated
- [x] T043 Port pure alarm lifecycle, due-ring, capacity, and auto-stop helpers (98 passing); audio/delivery and persistence remain gated
- [x] T044 Port pure campaign-update ledger helpers (101 passing); JSONL writes and alarm delivery remain gated
- [x] T045 Port pure account-watch fingerprint, link, status, and repost helpers (105 passing); live link checks remain gated
- [x] T046 Port pure trend dedupe, cache, and research-line helpers (108 passing); provider calls remain gated
- [x] T047 Port pure prospector filtering, budget, cursor, and score helpers (112 passing); live search/LLM/contact remain gated
- [x] T048 Port pure reminder ensure, due, digest, and done helpers (116 passing); state-file writes remain gated
- [x] T049 Port pure watchdog health, missed-run, queued, and resurrect helpers (120 passing); dispatch remains gated
- [x] T050 Port pure live-manager text, suppression, and rotation helpers (124 passing); fetch/delete/repair remain gated
- [x] T051 Port pure suggestion focus, market gate, cursor, and text helpers (127 passing); LLM/report writes remain gated
- [x] T052 Port pure clip-team guard, alternate filtering, and query helpers (130 passing); fallback/LLM/clipping remain gated
- [x] T053 Port pure settings override and typed-fallback helpers (132 passing); JSON file writes remain gated
- [x] T054 Port pure auditor overdue, freshness, frozen-checkout, and ledger helpers (136 passing); audit writes remain gated
- [x] T055 Port pure process-audit recovery, fingerprint, and duplicate helpers (139 passing); audit writes remain gated
- [x] T056 Port pure errorbox duplicate, missed-work, pace, and link helpers (143 passing); ledger/network effects remain gated
- [x] T057 Port pure skill-loader budget, append, and evolved-name helpers (146 passing); skill file/cache effects remain gated
- [x] T058 Port pure LLM verdict parsing helpers (148 passing); provider calls remain gated
- [x] T059 Port pure clip-pipeline text, ID, stream, and manifest helpers (151 passing); media/file effects remain gated
- [x] T060 Port shared ASCII tokenizer helpers (152 passing)
- [x] T061 Port pure web-radar query, cache, and context helpers (154 passing); network/cache effects remain gated
- [x] T062 Port pure executor tag, CTA, RapidAPI, and description helpers (157 passing); platform calls remain gated
- [x] T063 Port pure resume task, checkpoint, and fence helpers (160 passing); collection/file writes remain gated
- [x] T064 Port pure campaign-compliance caption, conflict, and duration helpers (163 passing); ffprobe/file effects remain gated
- [x] T065 Port pure main-audit summary and report helpers (165 passing); manager execution/report commits remain gated
- [x] T066 Port pure posting approval, decision, and result-text helpers (168 passing); Telegram/publishing effects remain gated
- [x] T067 Port pure master trend, engine, problem, and action helpers (171 passing); state/report I/O remains gated
- [x] T068 Port pure skill-discovery query, candidate, and install-decision helpers (174 passing); network/npx effects remain gated
- [x] T069 Port pure LLM reasoning, scratchpad, and final-text helpers (176 passing); provider calls remain gated
- [x] T070 Port pure LLM consensus tally and issue helpers (178 passing); model/debate calls remain gated
- [x] T071 Port pure clip manifest transitions and safe-path helpers (181 passing); manifest writes/file deletion remain gated
- [x] T072 Port pure radar draft selection helpers (183 passing); draft file/network effects remain gated
- [x] T073 Port pure approval summary and resolution outcome helpers (185 passing); executor/Telegram effects remain gated
- [x] T074 Port pure rewrite-candidate filtering, menu, and election fallback helpers (187 passing); model calls remain gated
- [x] T075 Port pure staggered retry and remake decision helpers (189 passing); publishing/durable queue effects remain gated
- [x] T076 Port pure executor Markdown-node and tweet-splitting helpers (191 passing); platform/file effects remain gated
- [x] T077 Port pure rewrite vote parsing helpers (192 passing); model calls remain gated
- [x] T078 Port pure Anything-API title and radar-line helpers (194 passing); subprocess/cache/network effects remain gated
- [x] T079 Port pure prospector HTML snippet and score-text parsing helpers (196 passing); fetch/LLM/state effects remain gated
- [x] T080 Port pure campaign-radar name, rate, score, and eligibility helpers (198 passing); fetch/keyboard/file/Git effects remain gated

## Convergence result

The verified pure core, pipeline layer, real Blood HTTP transport, JSON/JSONL merge helpers, pure Git conflict-text and decision helpers, pure universal-video, source-capture, AI adapter, state-queue, state-persistence, message-routing, alarm lifecycle, campaign-update ledger, account-watch, trend, prospector, reminder, watchdog, live-manager, suggestion, clip-team, settings, auditor, process-audit, errorbox, skill-loader, LLM-verdict, clip-pipeline, tokenizer, web-radar, executor-text, resume, compliance, main-audit, posting-schedule, master, skill-discovery, LLM-text, consensus, clip-transition, radar-draft, approval-resolution, rewrite-candidate, retry/remake, executor-content, rewrite-vote, Anything-API, prospector-parsing, and campaign-radar helpers, offline Python hybrid-adapter verification, and safe hybrid boundary are complete. The controlled live `getMe` call remains pending a secure token; actual Blood Git subprocess synchronization, live adapter replacement/parity approval, real media/source capture/provider execution, durable persistence, and production approval work are still pending.
