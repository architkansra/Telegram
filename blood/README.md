# Blood rewrite

Incremental pure-Blood rewrite of the Telegram bot core. The existing Python implementation is preserved while each Blood module is verified.

Implemented in `telegram_core`:

- Telegram command parsing with malformed-input handling
- Proposal storage and one-time approval resolution
- Strict approve/reject callback parsing
- Credential assignment redaction
- Result classification and bounded retry decisions

Verification from this directory:

```sh
/tmp/blood-toolchain/install/blood check
/tmp/blood-toolchain/install/blood lint
/tmp/blood-toolchain/install/blood test --engine vm
```

No external Blood packages, FFI, callbacks, real credentials, or live publishing are used. Telegram network transport, AI providers, state persistence, executors, and workflows remain pending migration.
