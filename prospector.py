"""PROSPECTOR — Harvey-style customer-hunting engine, HUMARE brains se.

Phase-1 (₹0): prospects dhundho (public sources) + ICP-score karo + CSV rakho.
Koi email send NAHI hota — sending phase-2 hai, skills/harvey/policy.md ke
anti-violation rules khulne pe hi. Prospects ka data sirf PUBLIC sources se:
DuckDuckGo lite search + homepage ka mailto contact. Koi guessed email nahi
(bounces = domain damage), koi login-walled scraping nahi.

Run pattern (R220 anti-violation study):
- GitHub Actions cron har 10 min (hard floor 5 min, lekin 5-min slots load me
  skip hote hain + quota waste) — short runs: PROSPECT_MINUTES + BUDGET cap.
- Har run event record karta hai — watchdog ko apni death batati hai.
"""

import asyncio
import csv
import json
import os
import re
import time
from datetime import datetime, timezone
from urllib.parse import unquote, urlparse

import httpx

import config
import errorbox
import llm

SKILLS_DIR = "skills/harvey"
PROSPECTS_DIR = os.path.join(config.STATE_DIR, "prospects")
PROSPECTS_PATH = os.path.join(config.STATE_DIR, "prospects.jsonl")
CURSOR_PATH = os.path.join(PROSPECTS_DIR, "cursor.json")
CSV_PATH = os.path.join(PROSPECTS_DIR, "latest.csv")

BUDGET = int(os.getenv("PROSPECT_BUDGET", "12"))
MINUTES = float(os.getenv("PROSPECT_MINUTES", "9"))
MIN_SCORE = int(os.getenv("PROSPECT_MIN_SCORE", "60"))
MAX_SEEDS = int(os.getenv("PROSPECT_MAX_SEEDS", "3"))
PER_SEED_RESULTS = int(os.getenv("PROSPECT_PER_SEED", "5"))
FETCH_TIMEOUT = float(os.getenv("PROSPECT_FETCH_TIMEOUT", "12"))

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}
_EMAIL_RE = re.compile(r"mailto:([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})")
_SCORE_RE = re.compile(r"SCORE\s*[:\-]?\s*(\d{1,3})")
_ANGLE_RE = re.compile(r"ANGLE\s*[:\-]?\s*(.+)")


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load_skills() -> dict:
    out = {}
    for name in ("icp", "policy", "seeds"):
        path = os.path.join(SKILLS_DIR, f"{name}.md")
        try:
            with open(path, encoding="utf-8") as handle:
                out[name] = handle.read()
        except Exception:
            out[name] = ""
    return out


def _load_known() -> set:
    known = set()
    try:
        with open(PROSPECTS_PATH, encoding="utf-8") as handle:
            for line in handle:
                try:
                    rec = json.loads(line)
                except Exception:
                    continue
                if rec.get("domain"):
                    known.add(rec["domain"])
    except Exception:
        pass
    return known


def _is_banned(domain: str) -> bool:
    hard_ban = ("crypto", "betting", "casino", "gambling", "porn", "adult")
    low = domain.lower()
    return any(b in low for b in hard_ban)


def _load_cursor() -> int:
    try:
        with open(CURSOR_PATH, encoding="utf-8") as handle:
            return int(json.load(handle).get("seed_index", 0))
    except Exception:
        return 0


def _save_cursor(index: int, seeds_total: int) -> None:
    os.makedirs(PROSPECTS_DIR, exist_ok=True)
    with open(CURSOR_PATH, "w", encoding="utf-8") as handle:
        json.dump({"seed_index": index % max(seeds_total, 1), "ts": _now_iso()}, handle)


def _parse_ddg_links(html: str, limit: int) -> list:
    urls = []
    for match in re.finditer(r'href="(//duckduckgo\.com/l/\?uddg=[^"]+|https?://[^"]+)"', html):
        raw = match.group(1)
        if raw.startswith("//duckduckgo.com/l/?uddg="):
            raw = unquote(raw.split("uddg=")[1].split("&")[0])
        if not raw.startswith("http"):
            continue
        host = urlparse(raw).netloc.lower()
        if not host or "duckduckgo" in host:
            continue
        if raw not in urls:
            urls.append(raw)
        if len(urls) >= limit * 3:
            break
    return urls


def _page_snippet(html: str) -> tuple:
    title_m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = re.sub(r"\s+", " ", title_m.group(1)).strip()[:120] if title_m else ""
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"\s+", " ", text).strip()
    return title, text[:600]


async def _search_seed(client: httpx.AsyncClient, query: str) -> list:
    # R221 chain: FreeSerp (no-key full-web, 3.1B pages) -> DuckDuckGo lite -> HN Algolia -> GitHub user search
    # (DDG datacenter IP ko 202 anomaly page deta hai — isliye FreeSerp pehle aur fallback zaroori)
    kw = _seed_keywords(query)
    try:
        resp = await client.get(
            "https://freeserp.ai/api.php",
            params={"q": kw, "index": "web", "size": PER_SEED_RESULTS},
        )
        if resp.status_code == 200:
            links = [
                h.get("url")
                for h in (resp.json().get("results") or [])
                if h.get("url") and not _is_banned(urlparse(h["url"]).netloc)
            ]
            if links:
                return links
    except Exception:
        pass
    try:
        resp = await client.get(
            "https://lite.duckduckgo.com/lite/", params={"q": query}, headers=HEADERS
        )
        if resp.status_code == 200:
            links = _parse_ddg_links(resp.text, PER_SEED_RESULTS)
            if links:
                return links
    except Exception:
        pass
    try:
        resp = await client.get(
            "https://hn.algolia.com/api/v1/search",
            params={"query": kw, "hitsPerPage": PER_SEED_RESULTS * 3},
        )
        if resp.status_code == 200:
            links = [
                h["url"]
                for h in resp.json().get("hits", [])
                if h.get("url") and not _is_banned(urlparse(h["url"]).netloc)
            ]
            if links:
                return links[: PER_SEED_RESULTS * 3]
    except Exception:
        pass
    try:
        # GitHub user search chhota query pasand karta hai — pehle 3 keywords
        gh_q = " ".join(kw.split()[:3])
        resp = await client.get(
            "https://api.github.com/search/users",
            params={"q": gh_q, "per_page": PER_SEED_RESULTS * 2},
            headers=HEADERS,
        )
        if resp.status_code == 200:
            return [item["html_url"] for item in resp.json().get("items", [])]
    except Exception:
        pass
    return []


def _seed_keywords(query: str) -> str:
    """site: operators, quotes aur noise hata ke saaf keywords."""
    words = []
    for w in re.split(r"\s+", query):
        w = w.strip('"')
        if w and not w.startswith("site:") and w not in ("site:",):
            words.append(w)
    return " ".join(words)[:80]


async def _score_prospect(brain_budget: list, icp: str, info: dict) -> tuple:
    """(score, angle) — brain se; hard-ban domains pehle hi filter ho chuke."""
    prompt = (
        f"{icp}\n\n---\nPROSPECT CANDIDATE:\nURL: {info['url']}\n"
        f"TITLE: {info['title']}\nPAGE SNIPPET: {info['snippet']}\n"
        f"CONTACT EMAIL FOUND: {info['email'] or 'none'}\n\n"
        "Is prospect ko ICP ke against score karo (0-100).\n"
        "Sirf ye do lines de, kuch aur nahi:\n"
        "SCORE: <number>\n"
        "ANGLE: <ek line - inko contact karte waqt kya angle use karein>"
    )
    system = (
        "You are a precise sales-qualification brain. Follow policy rules strictly: "
        "crypto/gambling/adult = SCORE: 0. Never invent facts about the prospect; "
        "judge only from the given snippet."
    )
    brain_budget[0] -= 1
    try:
        text = await llm.brain(prompt, system=system)
    except Exception:
        return -1, ""
    if not text:
        return -1, ""  # brain down — domain ko 'known' mat banao, agli cycle retry
    score_m = _SCORE_RE.search(text)
    angle_m = _ANGLE_RE.search(text)
    score = min(100, max(0, int(score_m.group(1)))) if score_m else 0
    angle = angle_m.group(1).strip()[:200] if angle_m else ""
    return score, angle


def _save_new(records: list) -> None:
    os.makedirs(PROSPECTS_DIR, exist_ok=True)
    with open(PROSPECTS_PATH, "a", encoding="utf-8") as handle:
        for rec in records:
            handle.write(json.dumps(rec, ensure_ascii=False) + "\n")
    # CSV export — sab prospects, score ke hisab se sorted
    all_rows = []
    try:
        with open(PROSPECTS_PATH, encoding="utf-8") as handle:
            for line in handle:
                try:
                    all_rows.append(json.loads(line))
                except Exception:
                    continue
    except Exception:
        pass
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["ts", "domain", "url", "title", "email", "score", "angle", "contact"],
            extrasaction="ignore",
        )
        writer.writeheader()
        for rec in sorted(all_rows, key=lambda r: -int(r.get("score", 0) or 0)):
            writer.writerow(rec)


async def run_prospector() -> dict:
    deadline = time.time() + MINUTES * 60
    skills = _load_skills()
    seeds = [line.strip() for line in skills.get("seeds", "").splitlines()
             if line.strip() and not line.startswith("#")]
    if not seeds:
        return {"examined": 0, "added": 0, "note": "no seeds"}
    known = _load_known()
    start_index = _load_cursor()
    budget = [BUDGET]
    examined = added = 0
    new_records = []

    async with httpx.AsyncClient(timeout=FETCH_TIMEOUT, follow_redirects=True) as client:
        for offset in range(MAX_SEEDS):
            if time.time() > deadline or budget[0] <= 0:
                break
            seed = seeds[(start_index + offset) % len(seeds)]
            try:
                urls = await _search_seed(client, seed)
            except Exception as exc:
                errorbox.record_event(
                    "prospect_seed_fail", seed[:40], f"{type(exc).__name__}: {str(exc)[:80]}"
                )
                continue
            for url in urls:
                if time.time() > deadline or budget[0] <= 0:
                    break
                domain = urlparse(url).netloc.lower().replace("www.", "")
                if not domain or domain in known or _is_banned(domain):
                    continue
                examined += 1
                try:
                    resp = await client.get(url, headers=HEADERS)
                except Exception:
                    continue
                if resp.status_code != 200 or len(resp.text) < 200:
                    continue
                title, snippet = _page_snippet(resp.text)
                emails = list(dict.fromkeys(_EMAIL_RE.findall(resp.text)))[:2]
                if budget[0] <= 0:
                    break
                score, angle = await _score_prospect(
                    budget,
                    skills.get("icp", ""),
                    {
                        "url": url,
                        "title": title,
                        "snippet": snippet,
                        "email": emails[0] if emails else "",
                    },
                )
                if score < 0:
                    continue  # brain empty tha — prospect kachra me nahi, retry hoga
                if score < MIN_SCORE:
                    known.add(domain)
                    continue
                rec = {
                    "ts": _now_iso(),
                    "domain": domain,
                    "url": url,
                    "title": title,
                    "email": emails[0] if emails else "",
                    "score": score,
                    "angle": angle,
                    "contact": "email" if emails else "dm-or-form",
                    "status": "new",
                }
                new_records.append(rec)
                known.add(domain)
                added += 1
                errorbox.record_event("prospect_found", domain, f"score {score} - {angle[:60]}")

    _save_cursor(start_index + MAX_SEEDS, len(seeds))
    if new_records:
        _save_new(new_records)
    errorbox.record_event(
        "prospect_cycle",
        "prospector",
        f"examined {examined}, added {added}, total known {len(known)} (budget left {budget[0]})",
    )
    return {"examined": examined, "added": added, "total": len(known)}


def main() -> None:
    try:
        summary = asyncio.run(run_prospector())
        print(f"prospector done: {summary}")
    except Exception as exc:
        errorbox.record_error("prospector", f"{type(exc).__name__}: {str(exc)[:120]}")
        print(f"prospector fail: {type(exc).__name__} - agli cycle dobara try karega")


if __name__ == "__main__":
    main()
