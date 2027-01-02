# Safe Hybrid Adapter and Security Plan

**Status**: Approved recommended path; implementation remains incremental

**Branch**: `vibe/blood-rewrite-88dab2`

**Date**: 2026-12-30

## Decision

Use a safe hybrid architecture. Blood owns deterministic, offline-testable logic. The existing Python implementation remains the live adapter layer until each Blood replacement has security review, parity tests, and explicit production verification.

This plan does not claim that the live project has been completely rewritten in Blood.

## Adapter Ownership

| Area | Blood pure logic | Live adapter retained in Python |
|---|---|---|
| Telegram commands, approvals, and message routes | `lib.blood`, `approvals.blood`, `callback.blood`, `router.blood` | `main.py` transport, owner checks, Telegram API, `router.py` persistence/delivery |
| Research, AI, account watch, trends, prospects, and suggestions | `research.blood`, `quality.blood`, `result.blood`, `ai_adapter.blood`, `llm_verdict.blood`, `llm_text.blood`, `llm_consensus.blood`, `llm_candidates.blood`, `account_watch.blood`, `trend.blood`, `prospector.blood`, `prospect_parse.blood`, `suggestion.blood` | `radar.py`, `llm.py`, `account_watcher.py`, `trend_engine.py`, `prospector.py`, `suggestion_manager.py`, provider/link network calls |
| Web radar | `web_radar.blood` | `web_radar.py`, public source fetches and cache writes |
| Anything API and campaign radar | `anything_api.blood`, `campaign_radar.blood` | `anything_api.py`, `campaign_radar.py`, subprocess/API fetches, Telegram keyboards, state/rules/Git writes |
| Executor text helpers | `executors_text.blood`, `executors_content.blood` | `executors.py` and platform API clients |
| Resume and text utilities | `text_tokens.blood`, `resume.blood` | `resume.py`, repository/state collection and file writes |
| Radar drafts | `radar_drafts.blood` | `cr_radar.py`, `deal_radar.py`, draft file reads and network fetches |
| Master reporting | `master.blood` | `master.py`, state/report file reads and writes |
| Skill discovery | `skill_discovery.blood` | `skill_discovery.py`, skills.sh network and npx install/remove |
| Skill loading | `skill_loader.blood` | `skill_loader.py`, skill file reads and cache writes |
| Error and link monitoring | `errorbox.blood` | `errorbox.py`, ledger writes, link verification, and Telegram lane delivery |
| Audit and manager oversight | `auditor.blood`, `audit_manager.blood`, `main_audit.blood` | `auditor.py`, `audit_manager.py`, `main_audit.py`, report/error-ledger reads and error recording |
| Posting schedule and approvals | `posting_schedule.blood`, `posting_retry.blood`, `approvals.blood` | `posting_schedule.py`, Telegram approval and publishing adapters |
| State, synchronization, reminders, and settings | `state.blood`, `state_queue.blood`, `state_persistence.blood`, `state_guard.blood`, `reminder.blood`, `settings.blood` helpers | `state_store.py`, `reminder.py`, `settings.py`, full `state_guard.py` JSON/Git sync |
| Publishing and live manager | `publishing.blood`, `manager.blood`, `live_manager.blood` | `executors.py`, `live_manager.py`, and platform API clients |
| Posting, clips, alarms, and campaign updates | `posting.blood`, `clip.blood`, `clip_pipeline.blood`, `campaign_compliance.blood`, `clip_team.blood`, `campaign.blood`, `universal_video.blood`, `source_capture.blood`, `source_direct.blood`, `alarm.blood`, `campaign_update.blood` | `posting_schedule.py`, `clip_pipeline.py`, `clip_team.py`, `alarm.py`, `campaign_alarm.py`, media/audio tools |
| Scheduling, workflows, and watchdog | `scheduler.blood`, `warmup.blood`, `watchdog.blood` | GitHub Actions, `watchdog.py`, and existing workflow adapters |

## Security Gates

1. Do not execute the Blood skill installer or add `Grant`, `--allow-ffi`, `--allow-callback`, or persistent toolchain/PATH changes without explicit approval.
2. Do not use Blood crypto/TLS in production. Any future HTTPS adapter requires a separately reviewed stack.
3. Keep secrets only in GitHub Secrets or gitignored local configuration. Never put credentials in code, tests, state, commits, or pull requests.
4. Preserve owner-only Yes/No approval, stranger rejection, fail-closed QA, and missing-key draft archiving.
5. Keep state validation fail-closed. Do not scrub conflicts, overwrite remote state, or bypass branch protection.
6. Offline tests must use dummy data and must not perform real publishing or claim production connectivity.

## Phase Gates

### Phase A — Pure Blood core and pipeline

- **Status**: Complete for the current modules.
- **Exit evidence**: `blood check`, zero lint findings, and 41 VM tests passing.

### Phase B — Safe hybrid verification

- **Status**: Current increment.
- **Exit evidence**: Python regression suite passes, adapter ownership is documented, and the diff contains no secrets or unrelated state changes.

### Phase C — Adapter review

For each live adapter, record its trust boundary, dependencies, failure modes, mocked contract tests, and security owner before replacing Python code.

### Phase D — Production verification

Require explicit owner approval, GitHub Secrets configuration, staged dry runs, and real connectivity evidence. Do not merge or publish automatically.

## Completion Criteria

The hybrid migration is complete only when every live adapter has an owner, security review, parity tests, and production verification evidence. Until then, the project remains **in progress**.

## Current Next Actions

- Keep full JSON/JSONL merge and Git synchronization in the reviewed Python layer.
- Keep Telegram, AI, publishing, and media network adapters in the Python layer.
- Add adapter-specific reviews before any future Blood replacement.
- Re-run Blood and Python suites after every increment.

The read-only Blood live adapter findings are recorded in [blood-live-adapter-review.md](./blood-live-adapter-review.md). Offline Python hybrid-adapter test evidence is recorded in [adapter-verification.md](./adapter-verification.md). The `tls.openssl` source review, real HTTP transport, locked dependencies, and live-call checklist are recorded in [openssl-ffi-checklist.md](./openssl-ffi-checklist.md). The real transport is implemented and offline-verified; the controlled live `getMe` call remains pending a secure `TELEGRAM_BOT_TOKEN`, and production publishing/deployment requires separate approval.
