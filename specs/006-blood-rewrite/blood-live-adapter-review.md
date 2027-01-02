# Blood Live Adapter Security Review

**Status**: Read-only review complete; implementation approval pending

**Compiler**: Blood 0.0.27 (`#b574eb11`)

**Date**: 2026-12-30

## Scope

This review inspected the locally installed Blood compiler documentation and offline package catalog. No package was installed, no dependency or grant was added, no FFI was enabled, and no live network request was made.

## Findings

### HTTP and TLS

- `http` provides HTTP/1.1 and HTTP/2 clients/servers, but its listed capabilities are `Clock`, `Fs`, `Net`, `Process`, `Random`, and `Scheduler`; it is not by itself a Telegram HTTPS solution.
- `http.tls`, `tls`, and `tls.io` are explicitly marked **unaudited; not for production** in the Blood package catalog.
- `tls.openssl` is marked early and requires Linux OpenSSL 3 plus FFI.
- `crypto.openssl`, `bls`, `kzg`, and `secp256k1` also require FFI.
- The standard `std.sys.Net` API exposes raw socket operations such as send/receive/close/sendfile; it does not provide a production TLS layer.
- The Blood package guide warns that cryptography and TLS are early, pre-alpha, and unaudited, and says not to use them in production.

### Current project state

- `blood/telegram_core/package.blood` has no dependencies, grants, or FFI configuration.
- No `package.lock` was created or changed during this review.
- Existing Blood code remains standard-library-only pure logic.

## Conclusion

A pure-Blood live Telegram/AI/publishing migration cannot be safely completed with the currently approved standard-library-only setup. Telegram and publishing APIs require reviewed HTTPS/TLS handling. The available Blood TLS options are either explicitly production-unsafe or require an FFI/OpenSSL security review and explicit approval.

## Required Approval Before Implementation

1. Identify the exact adapter and package/version to review, such as `tls.openssl` with OpenSSL 3, without enabling it automatically.
2. Approve or reject the required capabilities, dependency pins, FFI symbols, linker settings, and native library provenance.
3. Require certificate verification, hostname verification, secret redaction, bounded timeouts, and mocked endpoint tests.
4. Keep real credentials in GitHub Secrets or gitignored configuration; offline tests must use dummy data.
5. Obtain explicit owner approval before any production connection, publishing, deployment, or merge.

## Next Gate

Wait for explicit approval of a specific reviewed adapter. Until then, the safe hybrid boundary remains: Blood pure logic plus the existing Python live adapters.
