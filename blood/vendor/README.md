# Vendored Blood TLS Source

## Provenance

- Source: `anomalyco/blood`
- Tag: `v0.0.27`
- Commit: `635fdfc`
- Compiler: Blood `0.0.27 (#b574eb11, store vintage #b6a0044a)`
- License and third-party notices are included beside this file.

## Contents

The runtime `tls` and `tls.openssl` package files were copied from the exact tag. Upstream test files, `tls/io`, and the audit-onboarding document were excluded from this minimal scaffold. The vendored `tls/package.blood` omits test-only `verify` configuration because upstream tests are not vendored here.

## Verification

- Upstream offline native OpenSSL suite: **16/16 passed**.
- Telegram workspace offline native suite: **58/58 passed**, including the offline `provide { tls.openssl.Sys, tls.openssl.Live }` scaffold test.

## Security Boundary

The `tls` package is marked early/pre-alpha and unaudited. `tls.openssl` compiles a native C shim and dynamically links OpenSSL with full host-process privileges. This scaffold has no `.Net` capability and makes no live network request. It is not approved for production use; production connectivity requires separate explicit approval, reviewed trust roots, bounded timeouts, and secret redaction.
