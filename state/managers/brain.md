# 🧑‍💼 MANAGER: brain

Updated: 05:11 IST | Aaj: 0 posted / 0 failed / 0 draft
Errors (ledger): 120 | Events: 3 | autofix 3 / manual 1 / escalate 6

## Fails & wajah (10 recent)

- [2026-12-12T22:52] modelscope_kimi: HTTP 403
  - wajah (manual): key/secret ya setup chahiye - manager fix nahi kar sakta, over to human/manual
  - manager action: escalated: human/human ko over (report me likha hai)

- [2026-12-12T22:53] zai: ReadTimeout
  - wajah (autofix): transient - agle run me auto-retry hoga
  - manager action: retry built-in hai (3x) - agle run me khud try hoga

- [2026-12-12T23:00] cloudflare: HTTP 410
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - manager action: escalated: human deep-check pending

- [2026-12-12T23:00] groq: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-12T23:00] jina: HTTP 402
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - manager action: escalated: human deep-check pending

- [2026-12-12T23:00] deepseek: HTTP 402
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - manager action: escalated: human deep-check pending

- [2026-12-12T23:03] ollama: HTTP 402
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - manager action: escalated: human deep-check pending

- [2026-12-12T23:10] sambanova: HTTP 402
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - manager action: escalated: human deep-check pending

- [2026-12-12T23:13] plugsky: HTTP 429
  - wajah (autofix): pace slow karunga (interval badha)
  - manager action: pace fix skip (interval unknown)

- [2026-12-12T23:14] SABHII BRAINS DOWN (16 rotation + nim+gemini+groq sab empty) - content generation ruk gaya
  - wajah (escalate): unknown reason - over to human/manual deep-check
  - heal: quota/key check karo - circuit breaker 5 min me auto-retry karega
  - manager action: escalated: human deep-check pending

