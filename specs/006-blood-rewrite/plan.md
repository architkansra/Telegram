# Implementation Plan: Blood hybrid rewrite

**Branch**: `vibe/blood-rewrite-88dab2` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

## Summary

Build an incremental pure-Blood rewrite covering Telegram control flow and pure pipeline rules, with a safe hybrid boundary that preserves the existing Python live adapters.

## Technical Context

**Language/Version**: Blood 0.0.27 for pure logic; existing Python 3.12 adapters for live integrations

**Primary Dependencies**: Blood standard library only for new Blood code; no new Blood packages or FFI

**Testing**: `blood check --offline`, `blood lint`, and `blood test --engine native --offline` from `blood/`, plus `python3 -m unittest discover -s tests`

## Hybrid Boundary

- Blood modules own deterministic parsing, validation helpers, scheduling, state transitions, QA, and decision rules.
- Existing Python modules remain responsible for Telegram HTTPS, AI providers, durable JSON/Git synchronization, real publishing executors, media processing, and workflows.
- No production connectivity is claimed from offline tests. A Blood replacement for a live adapter requires security review and parity tests first.
- The detailed adapter ownership, security gates, phase exits, and completion criteria are in [adapter-security-plan.md](./adapter-security-plan.md).

## Constitution Check

- Owner approval remains fail-closed; unknown callback actions cannot resolve proposals.
- Secrets remain dummy test values only; no real credentials or publishing are used.
- Existing Python files remain intact until their Blood replacements are verified.
- Delivery uses the existing focused branch and draft pull request; merging requires explicit owner approval.

## Project Structure

```text
specs/006-blood-rewrite/
├── spec.md
├── plan.md
├── tasks.md
└── adapter-verification.md

blood/
├── workspace.blood
├── package.lock
├── telegram_core/
    ├── package.blood
    ├── lib.blood
    ├── approvals.blood
    ├── callback.blood
    ├── result.blood
    ├── scheduler.blood
    ├── state.blood
    ├── state_queue.blood
    ├── state_persistence.blood
    ├── router.blood
    ├── alarm.blood
    ├── campaign_update.blood
    ├── account_watch.blood
    ├── trend.blood
    ├── prospector.blood
    ├── prospect_parse.blood
    ├── reminder.blood
    ├── watchdog.blood
    ├── live_manager.blood
    ├── suggestion.blood
    ├── clip_team.blood
    ├── settings.blood
    ├── auditor.blood
    ├── audit_manager.blood
    ├── skill_loader.blood
    ├── llm_verdict.blood
    ├── clip_pipeline.blood
    ├── text_tokens.blood
    ├── web_radar.blood
    ├── executors_text.blood
    ├── executors_content.blood
    ├── resume.blood
    ├── campaign_compliance.blood
    ├── campaign_radar.blood
    ├── main_audit.blood
    ├── posting_schedule.blood
    ├── posting_retry.blood
    ├── master.blood
    ├── skill_discovery.blood
    ├── llm_text.blood
    ├── llm_consensus.blood
    ├── llm_candidates.blood
    ├── radar_drafts.blood
    ├── research.blood
    ├── quality.blood
    ├── warmup.blood
    ├── publishing.blood
    ├── content.blood
    ├── manager.blood
    ├── campaign.blood
    ├── state_guard.blood
    ├── json_merge.blood
    ├── jsonl_merge.blood
    ├── jsonl_trim.blood
    ├── git_conflict.blood
    ├── errorbox.blood
    ├── posting.blood
    ├── clip.blood
    ├── universal_video.blood
    ├── source_capture.blood
    ├── source_direct.blood
    ├── adapter.blood
    ├── anything_api.blood
    ├── telegram_api.blood
    ├── ai_adapter.blood
    ├── publish_adapter.blood
    ├── duplicate.blood
    ├── works.blood
    ├── expiry.blood
    ├── posting_state.blood
    └── http_adapter.blood
├── telegram_live/
    ├── package.blood
    ├── live.blood
    └── tls_adapter.blood
```
