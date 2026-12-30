# OpenSSL/FFI Security Checklist

**Status**: Offline scaffold implemented and verified; production approval pending

**Approved scope**: Read-only review followed by step-by-step `tls.openssl` adapter work

**Date**: 2026-12-30

## Source and Compiler Review

- Read-only `gh repo clone anomalyco/blood` succeeded.
- Reviewed exact tag `v0.0.27` at commit `635fdfc` because the installed compiler is Blood 0.0.27.
- The default development branch contains later migration notes; it was not used as the implementation target.
- Restored the official Blood 0.0.27 x86_64 archive into `/tmp` and verified SHA-256 `cf8ed8424b7a6bf28425c3464ba9f4d4c005bd0a3c424a14df612ece0e28878a`.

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
- Telegram offline native suite: **58/58 passed**, including the new offline OpenSSL `provide` scaffold test.
- The Telegram workspace has no `.Net` capability and no live endpoint.
- A mocked HTTP request/response adapter contract is verified; no real HTTP transport is wired.

## Current State

- Exact v0.0.27 runtime TLS source is vendored with license and provenance documentation.
- The Telegram package declares path dependencies for `tls` and `tls.openssl`; the OpenSSL edge explicitly uses `allow_ffi: true`.
- No real credential, publishing, deployment, production connection, or live network request was made.

## Required Checklist Before Production

1. Obtain separate explicit approval for production connectivity, publishing, deployment, or merge.
2. Review OpenSSL provenance and native links in the target environment.
3. Use explicit reviewed trust roots, certificate/hostname verification, bounded timeouts, and secret redaction.
4. Add mocked endpoint/contract tests with dummy credentials before any live call.
5. Keep the unaudited `tls` fallback and plaintext paths disabled.

## Next Gate

Production use remains blocked pending separate owner approval and target-environment security review.
