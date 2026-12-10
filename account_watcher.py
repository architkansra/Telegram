import json
import os
import time

import httpx

SEP = "━━━━━━━━━━━━━━━━━━━━"


def _report_dir() -> str:
    import config

    return os.path.join(config.STATE_DIR, "account_watcher")


def _read_jsonl(path: str, limit: int = 400) -> list:
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def _remind_delete(work: str, detail: str) -> None:
    try:
        import reminder

        reminder.add_item(f"[{work}] {detail[:140]}")
    except Exception:
        pass


def _queue_repost(work: str) -> None:
    try:
        import state_store

        state_store.queue_repost(work)
    except Exception:
        pass


async def _link_alive(url: str) -> tuple[bool, str]:
    try:
        async with httpx.AsyncClient(timeout=12, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0"}) as client:
            response = await client.get(url)
        return response.status_code < 400, f"HTTP {response.status_code}"
    except Exception as exc:
        return False, type(exc).__name__


async def _watch_one(work: str, hashes: dict, last_links: dict, dupe_errors: list, issues: list) -> list:
    import errorbox

    notes = []
    fp_list = hashes.get(work, [])
    if len(fp_list) >= 2 and fp_list[-1] == fp_list[-2]:
        detail = "SAME content 2 baar post hua - purana post delete karo, naya angle se repost karenge"
        notes.append(f"❌ {detail}")
        issues.append((work, "duplicate", detail))
        errorbox.record_error(
            work,
            "account watcher: same content fingerprint dobara post hua - duplicate live hai",
            heal="purana post platform se delete karo - errors fix karke repost hoga",
        )
        _remind_delete(work, "duplicate post delete karo - same content 2 baar live hai")
        _queue_repost(work)
    if any(work in str(e.get("detail", "")) for e in dupe_errors):
        notes.append("⚠️ dupe-regen chala (same content rok kar naya banaya gaya)")
    link = last_links.get(work, "")
    publish_domains = (
        "x.com", "twitter.com", "medium.com", "dev.to", "wordpress",
        "hashnode", "substack", "blogspot", "github.io", "buttondown",
        "itch.io", "gumroad", "printify", "pinterest.com", "bsky.app",
        "linkedin.com", "facebook.com", "instagram.com",
    )
    if link and not any(d in link for d in publish_domains):
        notes.append(f"ℹ️ non-publish link ({link[:60]}) - check skip")
        link = ""
    if link:
        alive, note = await _link_alive(link)
        if note == "HTTP 429":
            notes.append(f"⏳ rate-limit ({note}) - link check skip, agli cycle me dobara")
        elif alive:
            notes.append(f"✅ last post LIVE ({note})")
        else:
            detail = f"last post ka link dead/mismatch ({note}) - post delete ya fix + repost karo"
            notes.append(f"❌ {detail}")
            issues.append((work, "dead_post", detail))
            errorbox.record_error(
                work,
                f"account watcher: published link dead/nahi khul raha ({note}): {link[:100]}",
                heal="post delete/fix karo - agli cycle repost karegi",
            )
            _remind_delete(work, detail)
            _queue_repost(work)
    if not notes:
        notes.append("✅ koi issue nahi")
    return notes


async def run_account_watch(state: dict) -> dict:
    import errorbox

    today = time.strftime("%Y-%m-%d", time.gmtime())
    out_dir = _report_dir()
    path = os.path.join(out_dir, f"{today}.md")
    issues = []
    accounts = {}

    try:
        hashes = (state.get("content_hashes") or {})
        last_links = ((state.get("today") or {}).get("last_link") or {})
        dupe_errors = [
            e
            for e in _read_jsonl(os.path.join("state", "errors.jsonl"))
            if e.get("work") == "dupe_content" and e.get("ts", "") >= time.strftime("%Y-%m-%dT00:00:00Z", time.gmtime())
        ]

        works_names = sorted(set(hashes.keys()) | set(last_links.keys()))
        for work in works_names:
            try:
                notes = await _watch_one(work, hashes, last_links, dupe_errors, issues)
            except Exception as exc:
                errorbox.record_error(
                    work,
                    f"account watcher check fail: {type(exc).__name__}: {str(exc)[:120]}",
                    heal="agle round me is account ka check dobara hoga",
                )
                notes = [f"⚠️ check fail ({type(exc).__name__}) - agli round dobara"]
            accounts[work] = notes

        checked = len(accounts)
        problem = sum(1 for work, notes in accounts.items() if any("❌" in n for n in notes))
        os.makedirs(out_dir, exist_ok=True)
        lines = [
            "# 👁️ ACCOUNT ERROR WATCHER",
            "",
            f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST | "
            f"Accounts: {checked} | Problems: {problem} | Issues: {len(issues)}",
            "",
            f"Accounts: {checked} checked",
            f"Issues: {len(issues)} aaj (delete/fix-repost reminders pending_manual me add)",
            "",
            SEP,
            "",
            "## Har account ka hisaab",
            "",
        ]
        for work, notes in accounts.items():
            lines.append(f"### {work}")
            lines.append("")
            for note in notes:
                lines.append(f"- {note}")
            lines.append("")
        if issues:
            lines.extend([SEP, "", "## 🔴 Delete/fix list (bombs + reminders me bhi)"])
            lines.append("")
            for work, kind, detail in issues[:20]:
                lines.append(f"- [{work}] {kind}: {detail[:120]}")
            lines.append("")
        else:
            lines.extend([SEP, "", "Sab accounts clean — koi duplicate ya dead post nahi ✅", ""])
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
        return {"path": path, "accounts": checked, "problems": problem, "issues": len(issues)}
    except Exception as exc:
        errorbox.record_error(
            "account_watcher",
            f"account watch fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="state.json / errors.jsonl check karo",
        )
        return {"path": "", "accounts": 0, "problems": 0, "issues": 0}
