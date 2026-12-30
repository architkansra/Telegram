# OpenSSL/FFI Security Checklist

**Status**: Source review complete; native development prerequisites pending

**Approved scope**: Read-only review followed by step-by-step `tls.openssl` adapter work

**Date**: 2026-12-30

## Source and Compiler Review

- Read-only `gh repo clone anomalyco/blood` succeeded.
- Reviewed exact tag `v0.0.27` at commit `635fdfc` because the installed compiler is Blood 0.0.27.
- The default development branch contains later migration notes; it was not used as the implementation target.
- Restored the official Blood 0.0.27 x86_64 archive into `/tmp` and verified SHA-256 `cf8ed8424b7a6bf28425c3464ba9f4d4c005bd0a3c424a14df612ece0e28878a`.
- Blood check, lint, and the existing 57 VM tests pass after the toolchain restore.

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

## Native Environment

- OpenSSL runtime libraries `libssl.so.3` and `libcrypto.so.3` are present.
- With explicit approval, `libssl-dev` was installed; OpenSSL 3.5.10 headers now exist at `/usr/include/openssl/ssl.h` and `opensslv.h`.
- `pkg-config` remains missing.
- Clang 16+ and `lld` are missing; native lowering cannot start without them.

## Test Attempts

- `blood check --offline pkg/tls/openssl/` passed.
- `blood lint pkg/tls/openssl/` returned only an upstream advice finding.
- Native tests were refused because Clang 16+ is unavailable.
- VM tests were refused because these host-effect tests require native execution.
- No upstream test executed; no test failure in project code was observed.

## Current State

- No Blood package was added to the Telegram workspace.
- No dependency, grant, FFI, callback, linker, or persistent toolchain/PATH change was made.
- No live network request, real credential, publishing, deployment, or production connection was made.

## Required Checklist Before Implementation

1. Provide Clang 16+ and `lld` with explicit approval, or an approved compatible compiler path.
2. Run the upstream `tls.openssl` mocked tests with dummy fixtures before adding the adapter to Telegram.
3. Review OpenSSL provenance, exact native links, FFI symbols, and least-privilege capabilities.
4. Require TLS certificate/hostname verification, bounded timeouts, and secret redaction.
5. Obtain separate explicit approval before production connectivity, publishing, deployment, or merge.

## Next Gate

Clang 16+ and `lld` are required before native tests and adapter implementation.
