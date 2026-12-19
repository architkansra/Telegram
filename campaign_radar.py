"""CAMPAIGN RADAR — Part B (multi-site clipping-campaign scanner).

Part A (cr_radar.py) = Content Rewards ka engine.
Part B (ye file) = saare sites ke campaigns ek jagah, rules + video-sources
auto-record, aur Telegram pe ek neat digest (gaps ke saath, spam nahi).

Site adapters ek pattern follow karte hain: har adapter fetch+parse karke
normalized dicts deta hai. Jis site ka public data nahi hai (jaise Whop),
wo baad me reverse-api-engineer capture se client ban ke isi registry me
jud jayega — bina is file ke structure chhede.
"""

import json
import os
import re
from datetime import datetime, timezone
from urllib.parse import urlparse

import cr_radar

import config

STATE_DIR = os.path.join(config.STATE_DIR, "campaign_radar")
RULES_DIR = os.path.join(STATE_DIR, "rules")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
JOINED_PATH = os.path.join(STATE_DIR, "joined.jsonl")
CLIP_CHAT_PATH = os.path.join(config.STATE_DIR, "clip_chat.json")
BANNER = "🎬🎬🎬 CLIP FACTORY 🎬🎬🎬"
DIGEST_MAX = 5
DIGEST_COOLDOWN_MIN = 180
MIN_BUDGET_USD = 500.0
MIN_SEND_SCORE = float(os.getenv("CAMPAIGN_MIN_SCORE", "4.0"))
MAX_SEND_SCORE = float(os.getenv("CAMPAIGN_MAX_SCORE", "10.0"))
PUBLIC_VIDEO_DOMAINS = ("youtube.com", "youtu.be", "twitch.tv", "kick.com")

CR_JOIN = "https://contentrewards.com/c/campaigns/{}"

INDIA_PAY_SITES = {"content_rewards"}


def _norm_cr(camp: dict) -> dict:
    cid = str(camp.get("id") or camp.get("brand") or "")
    platforms = camp.get("platforms") or []
    plats = [p if isinstance(p, str) else str(p.get("name", "")) for p in platforms]
    desc = str(camp.get("description") or "")
    sources = re.findall(r"https?://[^\s|)\]]+", desc)
    return {
        "site": "content_rewards",
        "id": cid,
        "brand": (camp.get("brand") or "?"),
        "title": str(camp.get("title") or "").replace("$$", "$"),
        "budget_left": camp.get("availableBudgetRaw") or 0,
        "budget_total": camp.get("budgetTotalRaw") or 0,
        "rate": (camp.get("ratePer1kLabel") or "").lstrip("$") or "?",
        "platforms": plats,
        "category": camp.get("category") or "",
        "creators": camp.get("creatorCountRaw") or 0,
        "join_url": CR_JOIN.format(cid),
        "rules": desc,
        "sources": sources,
        "needs_application": bool(camp.get("requiresApplication")),
    }


async def _fetch_content_rewards() -> tuple[list[dict], str]:
    import httpx

    async with httpx.AsyncClient(timeout=cr_radar.TIMEOUT, follow_redirects=True, headers={"User-Agent": cr_radar.UA}) as client:
        response = await client.get(cr_radar.CAMPAIGNS_URL)
    if response.status_code != 200:
        return [], f"non-200 ({response.status_code})"
    camps = [c for c in cr_radar._parse_campaigns(response.text) if c.get("id")]
    return [_norm_cr(c) for c in camps], ""


ADAPTERS = {
    "content_rewards": _fetch_content_rewards,
}


def _safe_name(cid: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", cid)[:80]


def _save_rules_file(camp: dict) -> str:
    try:
        os.makedirs(RULES_DIR, exist_ok=True)
        path = os.path.join(RULES_DIR, f"{_safe_name(camp['id'])}.md")
        plats = ", ".join(camp["platforms"]) or "?"
        srcs = "\n".join(f"- {s}" for s in camp["sources"]) or "- (description me link nahi)"
        body = (
            f"# {camp['brand']} — {camp['title']}\n\n"
            f"- Site: {camp['site']}\n"
            f"- Join: {camp['join_url']}\n"
            f"- Rate: {camp['rate']} / 1k views\n"
            f"- Budget: ${camp['budget_left']:,.0f} bacha / ${camp['budget_total']:,.0f} total\n"
            f"- Platforms: {plats}\n"
            f"- India payout: haan ({camp['site']} INDIA_PAY_SITES me hai)\n"
            f"- Category: {camp['category']} | Creators: {camp['creators']}\n"
            f"- Application required: {'haan' if camp['needs_application'] else 'nahi'}\n"
            f"- Recorded: {datetime.now(timezone.utc).isoformat()}\n\n"
            f"## Video sources (description se)\n{srcs}\n\n"
            f"## Rules (campaign description)\n{camp.get('rules') or '(khaali)'}\n"
        )
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(body)
        return path
    except OSError:
        return ""


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save_state(state: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(STATE_PATH, "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass


async def instant_commit() -> int:
    """R275: radar state run ke dauran hi GitHub pe commit — 55-min cancel se bachao.

    Pehle ye state run ke END wale 'Commit state' step par depend karti thi,
    par python step 55-min pe cancel hota hai to wo step kabhi nahi chalta —
    isliye joined.jsonl / state.json / rules kabhi repo me pahunchi hi nahi.
    """
    try:
        import executors

        files = {STATE_PATH: ""}
        if os.path.exists(JOINED_PATH):
            files[JOINED_PATH] = ""
        if os.path.exists(CLIP_CHAT_PATH):
            files[CLIP_CHAT_PATH] = ""
        for name in os.listdir(RULES_DIR) if os.path.isdir(RULES_DIR) else []:
            path = os.path.join(RULES_DIR, name)
            if os.path.isfile(path):
                files[path] = ""
        committed = 0
        for path in files:
            try:
                with open(path, encoding="utf-8") as handle:
                    content = handle.read()
                rel = os.path.relpath(path, os.path.dirname(config.STATE_DIR)).replace(os.sep, "/")
                if await executors.commit_site_file(rel, content):
                    committed += 1
            except Exception:
                continue
        return committed
    except Exception:
        return 0


def get_clip_chat() -> int | None:
    try:
        with open(CLIP_CHAT_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        return int(data.get("chat_id")) if data.get("chat_id") else None
    except Exception:
        return None


def set_clip_chat(chat_id: int, title: str = "") -> None:
    try:
        os.makedirs(os.path.dirname(CLIP_CHAT_PATH), exist_ok=True)
        with open(CLIP_CHAT_PATH, "w", encoding="utf-8") as handle:
            json.dump({"chat_id": int(chat_id), "title": title, "ts": datetime.now(timezone.utc).isoformat()}, handle)
    except OSError:
        pass


def score_campaign(camp: dict) -> dict:
    """GOLDEN RULES scorer — rate, minimum-risk, budget, competition, platforms, sources.

    Industry research (2026): avg $1/1k, good $2+/1k; $2k-10k budget best zone;
    needs_application = friction; creators count = competition; sources = content milega.
    """
    score = 0.0
    reasons = []
    raw_rate = str(camp.get("rate", "?")).lstrip("$")
    rate = None
    try:
        if raw_rate.replace(".", "", 1).isdigit():
            rate = float(raw_rate)
    except Exception:
        rate = None
    if rate is None:
        reasons.append("rate ?")
    elif rate >= 4.0:
        score += 3.0
        reasons.append(f"premium rate ${rate}/1k")
    elif rate >= 2.0:
        score += 2.5
        reasons.append(f"achha rate ${rate}/1k")
    elif rate >= 1.0:
        score += 1.5
        reasons.append(f"avg rate ${rate}/1k")
    else:
        score += 0.5
        reasons.append(f"low rate ${rate}/1k")
    budget = camp.get("budget_left") or 0
    if budget >= 10000:
        score += 2.5
        reasons.append(f"solid budget ${budget:,.0f}")
    elif budget >= 2000:
        score += 2.0
        reasons.append(f"budget ${budget:,.0f} (2k-10k zone)")
    elif budget >= 500:
        score += 1.0
        reasons.append(f"chhota budget ${budget:,.0f}")
    else:
        reasons.append(f"budget sirf ${budget:,.0f}")
    if camp.get("needs_application"):
        score -= 1.5
        reasons.append("application chahiye")
    try:
        creators = int(camp.get("creators") or 0)
    except Exception:
        creators = 0
    if creators >= 500:
        score -= 1.0
        reasons.append(f"crowded ({creators} clippers)")
    elif creators >= 200:
        score -= 0.5
        reasons.append(f"competition medium ({creators})")
    elif creators:
        score += 0.5
        reasons.append(f"kam competition ({creators})")
    plats = [p.lower() for p in camp.get("platforms") or []]
    if not plats:
        score += 0.5
        reasons.append("platforms open")
    elif {"instagram", "youtube"} & set(plats):
        score += 1.0
        reasons.append("IG/YT allowed")
    if camp.get("sources"):
        score += 0.5
        reasons.append("source content hai")
    else:
        reasons.append("sources nahi mile")
    score = max(0.0, min(10.0, score))
    if score >= 7.0:
        verdict = "🟢 JOIN KARO"
    elif score >= 5.0:
        verdict = "🟡 TRY KARO"
    elif score >= 3.0:
        verdict = "🟠 WEAK"
    else:
        verdict = "🔴 SKIP"
    return {"score": round(score, 1), "verdict": verdict, "reasons": reasons}


def _digest(camps: list[dict], extra: int) -> str:
    parts = [BANNER, "", f"🎯 CAMPAIGN RADAR — {len(camps)} naye campaign{'s' if len(camps) != 1 else ''} mile", ""]
    for n, c in enumerate(camps, 1):
        plats = ", ".join(c["platforms"]) or "?"
        sc = c.get("_score") or {}
        parts.append(f"{n}) {c['brand']}" + (f" — {c['title']}" if c["title"] else ""))
        parts.append(f"   💰 ${c['budget_left']:,.0f} bacha · {c['rate']}/1k · {plats}")
        if sc:
            parts.append(f"   {sc.get('verdict', '')} SCORE {sc.get('score') or 0}/10 — {', '.join(sc.get('reasons', [])[:4])}")
        parts.append(f"   🔗 {c['join_url']}")
        if c["sources"]:
            parts.append(f"   🎬 {c['sources'][0]}")
        parts.append("")
    if extra:
        parts.append(f"+ {extra} aur bache — contentrewards.com/campaigns pe dekho")
        parts.append("")
    parts.append("Pehle link kholo aur site pe JOIN karo — phir wapas aake ✅ dabao, clips banana shuru.")
    return "\n".join(parts)


def _keyboard(camps: list[dict]):
    try:
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    except ImportError:
        return None
    rows = []
    for c in camps:
        sc = c.get("_score") or {}
        label = f"{sc.get('score', '?')}/10 · {c['brand'][:16]}"
        rows.append([
            InlineKeyboardButton(f"✅ {label}", callback_data=f"crjoin:{c['id']}"),
            InlineKeyboardButton("➖", callback_data=f"crskip:{c['id']}"),
        ])
    return InlineKeyboardMarkup(rows)


def _append_joined(entry: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(JOINED_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def joined_campaigns() -> list[dict]:
    try:
        with open(JOINED_PATH, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except OSError:
        return []


def handle_button(cid: str, joined: bool) -> str:
    state = _load_state()
    camp = (state.get("recent") or {}).get(cid)
    if not camp:
        return "❌ Ye campaign abhi list me nahi hai — naya digest aane pe wahi dabao"
    if joined:
        seen_joined = {j.get("id") for j in joined_campaigns()}
        if cid not in seen_joined:
            _append_joined({
                "id": cid,
                "ts": datetime.now(timezone.utc).isoformat(),
                "status": "joined",
                **camp,
            })
            _record(f"JOINED: {camp['brand']} — clip pipeline target ban gaya")
        return (
            f"✅ JOINED: {camp['brand']} — {camp['title']}\n\n"
            f"🎬 Bot ab isi campaign ke source videos se clips banayega\n"
            f"aur IG/YT pe post karega. Tera kaam khatam.\n\n"
            f"🔗 {camp['join_url']} — ye link jab submit karna ho tab kaam aayega\n"
            f"(CR pe clips submit karna ek baar manual hota hai).\n\n"
            f"⚠️ Auto-post ke liye 2 tokens (ek baar):\n"
            f"1. YouTube OAuth token\n2. Instagram Business token\n"
            f"Jab tak wo nahi — bot clips draft-ready queue me rakhega."
        )
    skipped = state.get("skipped") or {}
    skipped[cid] = datetime.now(timezone.utc).isoformat()
    state["skipped"] = skipped
    _save_state(state)
    return f"➖ Skip: {camp['brand']} — agli baar nahi bhejunga"


def _has_public_video_link(camp: dict) -> bool:
    sources = camp.get("sources") or []
    if isinstance(sources, str):
        sources = [sources]
    text = " ".join(str(source) for source in sources)
    text += " " + str(camp.get("rules") or camp.get("description") or "")
    for url in re.findall(r"https?://[^\s|)\]]+", text):
        host = (urlparse(url).hostname or "").lower()
        if any(host == domain or host.endswith("." + domain) for domain in PUBLIC_VIDEO_DOMAINS):
            return True
    return False


def _score_in_range(score) -> bool:
    return MIN_SEND_SCORE <= (score or 0) <= MAX_SEND_SCORE


def _eligible(camp: dict) -> bool:
    if (camp.get("budget_left") or 0) < MIN_BUDGET_USD:
        return False
    yt_ig = {"instagram", "youtube"}
    return yt_ig.intersection(p.lower() for p in camp["platforms"]) or not camp["platforms"]


def _delivery_note(chat: int, kind: str, n: int) -> None:
    try:
        import json as _json

        path = os.path.join(config.STATE_DIR, "messages.jsonl")
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(
                _json.dumps(
                    {
                        "type": "digest_sent",
                        "id": "campaign_radar",
                        "work": "digest",
                        "detail": f"{kind} → chat {chat}: {n} campaigns",
                        "ts": datetime.now(timezone.utc).isoformat(),
                    }
                )
                + "\n"
            )
    except Exception:
        pass


def _record(note: str, error: bool = False) -> None:
    try:
        import errorbox

        if error:
            errorbox.record_error("campaign_radar", note, heal="agle run me dobara try hoga")
        else:
            errorbox.record_event("campaign_radar", "digest", note)
    except Exception:
        pass


async def run_once(bot=None, chat_id: int | None = None, force: bool = False) -> dict:
    state = _load_state()
    seen = state.get("seen") or {}
    last_digest = state.get("last_digest_ts") or ""
    all_new: list[dict] = []
    site_status = {}
    for name, adapter in ADAPTERS.items():
        if name not in INDIA_PAY_SITES:
            site_status[name] = "skip (india payout supported nahi)"
            continue
        try:
            camps, err = await adapter()
        except Exception as exc:
            camps, err = [], f"{type(exc).__name__}: {str(exc)[:80]}"
        if err:
            site_status[name] = f"skip ({err})"
            _record(f"{name}: {err}", error=True)
            continue
        site_status[name] = f"{len(camps)} campaigns"
        for camp in camps:
            if camp["id"] in seen:
                continue
            all_new.append(camp)
            seen[camp["id"]] = {
                "brand": camp["brand"],
                "budget": camp["budget_left"],
                "ts": datetime.now(timezone.utc).isoformat(),
            }
    all_new.sort(key=lambda c: c.get("budget_left") or 0, reverse=True)
    for camp in all_new:
        _save_rules_file(camp)
    eligible = [c for c in all_new if _eligible(c) and _has_public_video_link(c)]
    # R291 JOIN NUDGE: koi naya campaign nahi, par joined bhi ZERO — top recent
    # campaigns ka reminder digest (live ✅ buttons ke saath) dobara bhejo.
    # Nudge ALAG timestamp use karta hai (last_nudge_ts) — naye campaigns ka
    # 180-min cooldown nudge se reset NAHI hota, aur bheje-hue dubara "naye"
    # nahi bante (seen untouched). ➖ skip kiye hue campaigns nudge me nahi aate.
    is_nudge = False
    if not eligible:
        try:
            with open(JOINED_PATH, encoding="utf-8") as _fh:
                _joined = sum(1 for _ln in _fh if _ln.strip())
        except OSError:
            _joined = 0
        skipped_ids = set((state.get("skipped") or {}).keys())
        _recent = state.get("recent") or {}
        if _joined == 0 and _recent:
            picks = []
            for cid, c in sorted(_recent.items(), key=lambda kv: kv[1].get("score") or 0, reverse=True)[:DIGEST_MAX * 2]:
                if cid in skipped_ids:
                    continue
                if not _score_in_range(c.get("score")):
                    continue
                rc = dict(c, platforms=c.get("platforms") or [])
                if not _eligible(rc) or not _has_public_video_link(rc):
                    continue
                picks.append(
                    dict(
                        rc,
                        id=cid,
                        _score={"score": c.get("score"), "verdict": c.get("verdict", "")},
                    )
                )
                if len(picks) >= DIGEST_MAX:
                    break
            if picks:
                eligible = picks
                is_nudge = True
    for camp in all_new:
        camp["_score"] = score_campaign(camp)
    eligible = [
        c for c in eligible
        if _score_in_range((c.get("_score") or {}).get("score")) and _has_public_video_link(c)
    ]
    eligible.sort(key=lambda c: (c["_score"].get("score") or 0, c.get("budget_left") or 0), reverse=True)
    recent = state.get("recent") or {}
    for camp in all_new:
        recent[camp["id"]] = {
            "brand": camp["brand"],
            "title": camp["title"],
            "rate": camp["rate"],
            "budget_left": camp["budget_left"],
            "join_url": camp["join_url"],
            "sources": camp["sources"],
            "score": camp["_score"]["score"],
            "verdict": camp["_score"]["verdict"],
        }
    state["recent"] = dict(sorted(recent.items(), key=lambda kv: kv[1].get("budget_left") or 0, reverse=True)[:60])
    sent = 0
    clip_chat = get_clip_chat()
    router_chat = None
    try:
        import router as router_mod

        route = router_mod.get_route("clips")
        router_chat = int(route) if route else None
    except Exception:
        router_chat = None
    target_chat = clip_chat or router_chat or chat_id
    if eligible and bot is not None and target_chat:
        _ref_ts = state.get("last_nudge_ts") if is_nudge else last_digest
        cooldown_ok = True
        if _ref_ts and not force:
            try:
                age_min = (datetime.now(timezone.utc) - datetime.fromisoformat(_ref_ts)).total_seconds() / 60
                cooldown_ok = age_min >= (30 if is_nudge else DIGEST_COOLDOWN_MIN)
            except Exception:
                cooldown_ok = True
        if cooldown_ok:
            digest = _digest(eligible[:DIGEST_MAX], max(0, len(eligible) - DIGEST_MAX))
            if is_nudge:
                digest = (
                    "🔁 REMINDER — abhi tak ZERO joins hue. Ye top picks hain: "
                    "pehle link kholo, site pe JOIN karo, phir wapas aake ✅ dabao.\n\n" + digest
                )
            keyboard = _keyboard(eligible[:DIGEST_MAX])
            try:
                await bot.send_message(chat_id=target_chat, text=digest, reply_markup=keyboard)
                sent = len(eligible[:DIGEST_MAX])
                _delivery_note(target_chat, "NUDGE" if is_nudge else "DIGEST", sent)
                if is_nudge:
                    state["last_nudge_ts"] = datetime.now(timezone.utc).isoformat()
                else:
                    state["last_digest_ts"] = datetime.now(timezone.utc).isoformat()
                _record(f"digest bheja → chat {target_chat}: {sent} campaigns ({'NUDGE — joins zero' if is_nudge else 'naye'})")
            except Exception as exc:
                _record(f"digest send fail ({target_chat}): {type(exc).__name__}: {str(exc)[:80]}", error=True)
                # R291d FALLBACK: direct send fail → clips lane se bhejo (route + owner fallback)
                try:
                    import router as router_mod

                    ok_fb = router_mod.send_lane("clips", digest[:4000], fallback_chat=os.environ.get("CHAT_ID", ""))
                    _delivery_note(target_chat, f"NUDGE-FALLBACK-DM ({target_chat} fail)" if is_nudge else "DIGEST-FALLBACK-DM", sent)
                    if is_nudge:
                        state["last_nudge_ts"] = datetime.now(timezone.utc).isoformat()
                    else:
                        state["last_digest_ts"] = datetime.now(timezone.utc).isoformat()
                    _record(f"digest fallback lane se bheja ({sent} campaigns)")
                except Exception as exc2:
                    _record(f"fallback bhi fail: {type(exc2).__name__}: {str(exc2)[:80]}", error=True)
    state["seen"] = seen
    state["last_run"] = datetime.now(timezone.utc).isoformat()
    state["last_new"] = len(all_new)
    state["sites"] = site_status
    _save_state(state)
    await instant_commit()
    return {
        "new": len(all_new),
        "eligible": len(eligible),
        "digest_sent": sent,
        "sites": site_status,
        "top": [f"{c['brand']} — ${c['budget_left']:,.0f} @ {c['rate']}/1k" for c in all_new[:3]],
    }
