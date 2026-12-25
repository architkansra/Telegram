# AGENTS — Rulebook (fixed, har session follow karo)

## Session start (har naye session me pehle 3 kaam)
1. `CHECKPOINT.md` padh — poora context: kya bana, kyu, kya seekha
2. `state/state.json` padh — `next_action` me EXACT resume point
3. `git status` + latest commits dekh — repo ka real state hi source of truth hai,
   chat history NAHI

## Spec Kit mandatory coding rule
Har code, config, test, ya bot-workflow change me installed Spec Kit ka relevant
`/speckit-*` skill use karna mandatory hai. Feature ke liye
`/speckit-specify` → `/speckit-plan` → `/speckit-tasks` → `/speckit-implement` →
`/speckit-converge` use karo. Chhoti fix ke liye bhi lightweight spec + ordered
tasks record karo, phir implement aur converge karo; sirf code likhkar skip mat karo.
Ambiguity ya quality risk ho to `/speckit-clarify`, `/speckit-checklist`, aur
`/speckit-analyze` bhi use karo. Skill unavailable ho to pehle use install/enable
karo; user ki explicit exception ke bina Spec Kit skip mat karo.

## Root-cause chain rule
Koi bhi fix karne se pehle asli failure dekho (log/test/repro), guessed symptom fix
mat karo. Har fix ke baad wahi failing check dobara chalao.

## Mid-round backup rule
Session round ke beech mar sakta hai — 4 trigger points par commit + push:
1. Naya file/feature kaam kar raha hai (compile/smoke pass) → commit
2. Koi decision final hua (add/reject/replace) → commit
3. Research ka result nikla → commit
4. Session end, chahe adhoora ho → `[mid-round] WIP` commit + state me resume-point

Commit prefix convention: normal work = plain message, adhoora = `[mid-round] ...`.

## Zero-loss rule
- `/tmp` me kuch bana jo valuable hai → turant repo me copy + commit
- Secrets KABHI code/state/PR me nahi — sirf GitHub Secrets ya `.env` (gitignored)
- Har naye data/API integration pe 5-sawaal sweep: repo me copy? commit? /tmp
  inventory? scripts committed? unimportable cheez RESTORE.md me?

## Import rule
Naya code likhne se pehle existing pattern dekho (executors.py, agents/base.py,
works.py) — same style, no comments, Hinglish user-facing errors.

## Bot design rules (break mat karna)
- Har naya work = `works.py` CATALOG entry + executor (ya exec_draft default)
- Har work ka Yes/No — koi work auto-run nahi hoga bina approval ke
  (exception: `requires_approval=False` report agent)
- Key missing ho to: Hinglish clear message + draft archive (kuch waste nahi)
- Naya executor: `config.*` key check → missing ho to `_key_missing()` message →
  hamesha `_archive()` se repo me backup
- ToS-safe hosting: sirf 30-min short runs, keep-alive loop kabhi nahi

## Verification rule
Commit se pehle: `python3 -m py_compile` (sab touched files) + smoke test
(jitna possible ho bina real keys ke — dummy env se executor dispatch verify hota hai).
