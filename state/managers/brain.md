# 🧑‍💼 MANAGER: brain

Updated: 00:16 IST | Aaj: 0 posted / 0 failed / 0 draft
Errors (ledger): 8 | Events: 0 | autofix 5 / manual 0 / escalate 3

## Fails & wajah (8 recent)

- [2026-12-10T08:04] nim: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T08:06] gemini: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T08:17] gemini: HTTP 503
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T10:58] gemini: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-10T11:00] github_models: ConnectError
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-10T11:10] groq: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-10T11:10] SAAARE BRAINS DOWN (nim+gemini+groq+github_models sab empty) - content generation ruk gaya
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - heal: quota/key check karo - circuit breaker 5 min me auto-retry karega
  - manager action: escalated: Mistral deep-check pending

- [2026-12-10T18:44] SAAARE BRAINS DOWN (nim+gemini+groq+github_models sab empty) - content generation ruk gaya
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - heal: quota/key check karo - circuit breaker 5 min me auto-retry karega
  - manager action: escalated: Mistral deep-check pending

