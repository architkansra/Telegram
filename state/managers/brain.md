# 🧑‍💼 MANAGER: brain

Updated: 13:12 IST | Aaj: 0 posted / 0 failed / 0 draft
Errors (ledger): 50 | Events: 0 | autofix 4 / manual 1 / escalate 5

## Fails & wajah (10 recent)

- [2026-12-11T07:06] github_models: ConnectError
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-11T07:11] SAAARE BRAINS DOWN (nim+gemini+groq+openrouter+github_models sab empty) - content generation ruk gaya
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - heal: quota/key check karo - circuit breaker 5 min me auto-retry karega
  - manager action: escalated: Mistral deep-check pending

- [2026-12-11T07:17] mistral: HTTP 402
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-11T07:20] gemini: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-11T07:23] cloudflare: HTTP 401
  - wajah (manual): key/secret ya setup chahiye - manager fix nahi kar sakta, over to Mistral/manual
  - manager action: escalated: human/Mistral ko over (report me likha hai)

- [2026-12-11T07:23] sambanova: HTTP 410
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-11T07:28] sambanova: HTTP 402
  - wajah (escalate): unknown reason - over to Mistral/manual deep-check
  - manager action: escalated: Mistral deep-check pending

- [2026-12-11T07:35] gemini: HTTP 503
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-11T07:40] nim: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-11T07:42] zai: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

