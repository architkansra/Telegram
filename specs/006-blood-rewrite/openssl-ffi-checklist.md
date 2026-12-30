# OpenSSL/FFI Security Checklist

**Status**: Real Blood transport implemented; controlled live `getMe` pending a secure token

**Approved scope**: Step-by-step `tls.openssl` and real HTTP transport implementation with mocked tests before a controlled `getMe` call

**Date**: 2026-12-30

## Source and Compiler Review

- Read-only `gh repo clone anomalyco/blood` succeeded.
- Reviewed exact tag `v0.0.27` at commit `635fdfc3b31d20361847ba01d5da6d3fd8193937`.
- Restored the official Blood 0.0.27 x86_64 archive into `/tmp` and verified SHA-256 `cf8ed8424b7a6bf28425c3464ba9f4d4c005bd0a3c424a14df612ece0e28878a`.
- `blood/package.lock` pins six first-party dependencies to that tag and their exact tree hashes.

## `tls.openssl` Findings at v0.0.27

- Linux-only OpenSSL 3.0+ TLS 1.3 client backend.
- Compiles `tls_shim.c` as C11 and dynamically links native `libssl` and `libcrypto`.
- Requires explicit `Dep { name: "tls.openssl", allow_ffi: true, caps: [.Fs, .Random] }` and `provide { tls.openssl.Sys, tls.openssl.Live }`.
- Native code runs with full host process privileges; Blood does not sandbox foreign libraries.
- The manifest restricts FFI to exactly 12 `blood_tls_*` symbols.
- No silent fallback to unaudited TLS or plaintext; server operations fail closed.
- No implicit `openssl.cnf`, default CA path, or default trust-store loading; anchors must come from an explicit `TrustStore`.
- Certificate verification uses SAN entries only, explicit time, and TrustStore deny-set checks.
- `.Fs` is declared only for the `tls` dependency's `TrustStore.system()` requirement; `.Random` reflects OpenSSL's OS-seeded DRBG.

## Native Environment and Tests

- With explicit approval, `libssl-dev` installed OpenSSL 3.5.10 headers and native link files.
- With explicit approval, Clang 19.1.7 and LLD 19.1.7 were installed.
- Upstream offline native OpenSSL suite: **16/16 passed**.
- Telegram offline native suite: **62/62 passed**; lint has **0 findings**.
- The real `telegram_live` transport compiles, and its missing-token path exits with code `2` without making a request.

## Current State

- `telegram_live` declares direct first-party dependencies for `http`, `html`, `schedule`, `tls`, `tls.io`, and `tls.openssl`; no duplicate grant entries are needed.
- The OpenSSL edge explicitly uses `allow_ffi: true` and authorized `provide` wiring.
- No real credential was read or printed, and no live network request was made because `TELEGRAM_BOT_TOKEN` is absent from both the environment and dotenv configuration.
- Publishing, deployment, and merge remain separate approval gates.

## Required Checklist Before Live/Production Use

1. Configure `TELEGRAM_BOT_TOKEN` through an approved secure environment or secret store; never paste it into chat or commit it.
2. Run the controlled `getMe` entrypoint and verify only the status/result without logging the token or response body.
3. Review OpenSSL provenance and native links in the target environment.
4. Use explicit reviewed trust roots, certificate/hostname verification, bounded timeouts, and secret redaction.
5. Keep unaudited TLS fallback and plaintext paths disabled; obtain separate approval for publishing, deployment, or merge.

## Next Gate

A secure `TELEGRAM_BOT_TOKEN` is required before the controlled live `getMe` call can run.
