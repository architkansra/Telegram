# 🧑‍💼 MANAGER: brain

Updated: 04:39 IST | Aaj: 0 posted / 0 failed / 0 draft
Errors (ledger): 25 | Events: 0 | autofix 6 / manual 0 / escalate 4

## Fails & wajah (10 recent)

- [2026-12-10T20:27] gemini: HTTP 503
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T21:33] github_models: ConnectError
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-10T21:38] gemini: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-10T21:53] nim: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T22:24] github_models: ConnectError
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-10T22:33] gemini: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-10T22:46] nim: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-10T22:46] groq: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-10T22:46] SAAARE BRAINS DOWN (nim+gemini+groq+github_models sab empty) - content generation ruk gaya
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - heal: quota/key check karo - circuit breaker 5 min me auto-retry karega
  - manager action: escalated: Mistral deep-check pending

- [2026-12-10T23:07] github_models: ConnectError
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

