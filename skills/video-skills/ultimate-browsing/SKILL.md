---
name: ultimate-browsing
description: Public web page and metadata fallback for clipping research when a normal fetch cannot read a public page.
source: https://skills.sh/code-yeongyu/lazycodex/ultimate-browsing
---

# Ultimate Browsing

## Capabilities
- Read public page text, metadata, and archive snapshots with provenance.
- Prefer official public APIs and existing read-only fetchers before escalation.

## Bot rules
- Public/read-only pages only.
- Never use WAF bypass, TLS impersonation, stealth browsers, captcha solving, cookie extraction, or login-gated automation.
- If a page remains blocked, return the blocker to the clipping council instead of bypassing access controls.
