# Blood rewrite

Incremental pure-Blood rewrite of the Telegram bot. The existing Python implementation is preserved while each Blood module is verified.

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

Verification from this directory:

```sh
/tmp/blood-toolchain/install/blood check
/tmp/blood-toolchain/install/blood lint
/tmp/blood-toolchain/install/blood test --engine vm
```

Current result: **32 tests passed**. No external Blood packages, FFI, callbacks, real credentials, or live publishing are used. Telegram network transport, AI providers, durable state persistence/state_guard, publishing executors, clipping/media pipelines, and workflows remain pending migration. SHA fingerprinting is intentionally not implemented until its crypto requirements are reviewed.
