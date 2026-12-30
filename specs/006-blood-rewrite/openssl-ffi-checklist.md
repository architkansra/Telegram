# OpenSSL/FFI Security Checklist

**Status**: Blocked at package-source access; no implementation performed

**Approved scope**: Read-only review followed by step-by-step `tls.openssl` adapter work

**Date**: 2026-12-30

## Read-only Attempt

From `blood/telegram_core`, the following read-only package commands were attempted:

- `blood pkg add tls.openssl --dry-run`
- `blood pkg info tls.openssl`
- `blood pkg why tls.openssl`

The dry-run attempted to clone `https://github.com/anomalyco/blood.git` and failed with:

```text
fatal: unable to access 'https://github.com/anomalyco/blood.git/': CONNECT tunnel failed, response 403
```

`pkg info` and `pkg why` reported that `tls.openssl` was not present in `package.lock` or the workspace. No package lock was created.

## Current State

- No Blood package was installed or added.
- No dependency, grant, FFI, callback, linker, or toolchain change was made.
- No live network request or production connection was made.
- The 403 was not bypassed through another repository, proxy, credential, or tool.

## Required Checklist Before Implementation

1. Make the exact `anomalyco/blood` package source available to the approved build environment and pin the reviewed version/commit.
2. Review OpenSSL 3 provenance, native library links, FFI symbols, and the required capabilities with least privilege.
3. Require TLS certificate and hostname verification, bounded timeouts, and secret redaction.
4. Add mocked endpoint/contract tests with dummy credentials before any live call.
5. Obtain separate explicit approval before production connectivity, publishing, deployment, or merge.

## Next Gate

Package-source access must be fixed or the reviewed source must be supplied through an approved channel. Implementation remains blocked until then.
