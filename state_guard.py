"""STATE GUARD — conflict-marker scrubber (R271).

Root cause: poster/warmup `_git_sync` ka `git pull --rebase --autostash` jab
conflict karta hai to markers (`<<<<<<< Updated upstream` / `>>>>>>> Stashed
changes`) seedha working files me aa jaate hain — aur agli line ka
`git add state/` wahi markers commit kar deta hai (176 corrupt backups ka kaaran).

Fix: har autocommit se PEHLE scrub_all() — markers wali files se conflict block
nikaal ke local (Stashed changes = fresher bot state) side rakhta hai. JSON
files ke liye dono sides deep-merge karke valid JSON banata hai.
"""

import glob
import json
import os
import re

MARKER = "<<<<<<<"


def _deep_merge(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def _scrub_text(text: str, keep_side: int = 2) -> str:
    while MARKER in text:
        m = re.search(r"<<<<<<< [^\n]*\n(.*?)\n?=======\n(.*?)\n?>>>>>>> [^\n]*\n?", text, re.S)
        if not m:
            lines = [l for l in text.splitlines() if not l.strip().startswith(("<<<<<<<", "=======", ">>>>>>>"))]
            return "\n".join(lines) + "\n"
        text = text[: m.start()] + m.group(keep_side) + "\n" + text[m.end():]
    return text


def _merge_hook(pairs):
    d = {}
    for k, v in pairs:
        if k in d and isinstance(d[k], dict) and isinstance(v, dict):
            d[k] = _deep_merge(d[k], v)
        else:
            d[k] = v
    return d


def _fix_json(path: str) -> bool:
    text = open(path, encoding="utf-8", errors="replace").read()
    if MARKER not in text:
        return False
    m = re.search(r"<<<<<<< [^\n]*\n(.*?)\n?=======\n(.*?)\n?>>>>>>> [^\n]*\n?", text, re.S)
    body = text
    if m:
        pre = text[: m.start()].rstrip().rstrip(",")
        post = text[m.end():]
        ours = m.group(1).strip().rstrip(",")
        theirs = m.group(2).strip().rstrip(",")
        full = f"{pre},\n{ours},\n{theirs}{post}"
        try:
            data = json.loads(full, object_pairs_hook=_merge_hook)
            open(path, "w", encoding="utf-8").write(json.dumps(data, indent=2) + "\n")
            return True
        except Exception:
            body = _scrub_text(text)
    body = _trim_after_close(body)
    try:
        data = json.loads(body)
        open(path, "w", encoding="utf-8").write(json.dumps(data, indent=2) + "\n")
        return True
    except Exception:
        open(path, "w", encoding="utf-8").write(_scrub_text(text))
        return False


def _trim_after_close(text: str) -> str:
    depth = 0
    started = False
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith(("<<<<<<<", ">>>>>>>")) or s in ("Updated upstream", "Stashed changes") or s == "=======":
            continue
        out.append(line)
        depth += line.count("{") + line.count("[") - line.count("}") - line.count("]")
        if started and depth == 0:
            break
        if "{" in line or "[" in line:
            started = True
    return "\n".join(out)


def scrub_all(roots=("state", "bank")) -> int:
    """Har conflicted file saaf karo. Return: kitni files fix hui."""
    fixed = 0
    for root in roots:
        for path in glob.glob(f"{root}/**", recursive=True):
            if not os.path.isfile(path) or path.endswith(".corrupt"):
                continue
            try:
                with open(path, encoding="utf-8", errors="replace") as handle:
                    if MARKER not in handle.read(4_000_000):
                        continue
            except OSError:
                continue
            try:
                if path.endswith(".json") and _fix_json(path):
                    fixed += 1
                elif path.endswith(".json") or path.endswith(".jsonl"):
                    text = open(path, encoding="utf-8", errors="replace").read()
                    open(path, "w", encoding="utf-8").write(_scrub_text(text))
                    fixed += 1
                else:
                    text = open(path, encoding="utf-8", errors="replace").read()
                    open(path, "w", encoding="utf-8").write(_scrub_text(text))
                    fixed += 1
            except OSError:
                pass
    return fixed
