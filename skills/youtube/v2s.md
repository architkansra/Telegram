# VIDEO-TO-SKILL PIPELINE (transcript-evidence mode) — R227

Tool studied: **brenoepics/video-to-skill** (213⭐, MIT, Rust) — video → verified installable agent skill.
Local binary: `/tmp/v2s/vts-extract` v0.5.0 (`gh release download v0.5.0 --repo brenoepics/video-to-skill --pattern "vts-extract-linux-x86_64.tar.gz"`).

## Sandbox reality (tested 2026-12-15)

| Piece | Status |
|---|---|
| vts-extract binary | ✅ runs (`--version` = 0.5.0) |
| ffmpeg | ✅ via `pip install imageio-ffmpeg` + symlink to `~/.local/bin/ffmpeg` |
| yt-dlp | ✅ `pip install yt-dlp`; needs `--js-runtimes node --remote-components ejs:github` (node preinstalled) |
| Video download | ❌ **HTTP 403** — googlevideo media CDN blocks datacenter IP (every player client; same root cause as obscura/yt-dlp history R223b) |
| Subtitle download | ✅ **WORKS** — `--write-auto-subs --skip-download` pulls VTT fast (different endpoint) |
| whisper models | ⏸ not needed in transcript mode (would need ~90MB HF download) |

## Working recipe (repeatable, ToS-safe)

1. `yt-dlp --js-runtimes node --remote-components ejs:github --write-auto-subs --sub-langs en --skip-download -o NAME URL`
2. Parse VTT → dedupe rolling cues → (timestamp, text) list
3. Distill steps with our brains; cite each step `[t=MM:SS]` from cue timestamps
4. Write skill package: `skills/video-skills/<slug>/SKILL.md` (v2s frontmatter conventions:
   name=dir-name, description=trigger text, steps with evidence+caveats+confidence, gaps section)
5. Honesty rules (from v2s SECURITY/threat model): no fabricated steps for non-procedural
   videos; low-confidence marks where unclear; income claims = creator claims, flagged low.

## Full media mode (when frames possible)
Needs: `vts-extract check --fix` (whisper ggml-small-q8_0 + silero) + working video download.
Blocked here by CDN 403 — retry from a residential IP or Actions runner with proxy. Full pipeline:
`vts-extract extract URL → LLM distills procedure.json (references/ir-format.md) → vts-extract compile --ir → skill package`.

## First skill produced
`skills/video-skills/ai-passive-income-blueprint/SKILL.md` (from RTKGXiN9V9c, 6 steps, transcript-evidence).
