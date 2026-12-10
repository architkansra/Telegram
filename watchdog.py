import json
import os
import subprocess
import sys
import time

BRANCH = sys.argv[1] if len(sys.argv) > 1 else "main"
STALE_SECONDS = 7200
STATE_PATH = "state/state.json"


def load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return {}


def heartbeat_age(state: dict) -> float:
    hb = state.get("heartbeat", 0)
    if not hb:
        return 1e12
    return max(0.0, time.time() - float(hb))


def last_action_run() -> str:
    try:
        proc = subprocess.run(
            ["gh", "api", "repos/{owner}/{repo}/actions/workflows/bot.yml/runs?per_page=1"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if proc.returncode != 0:
            return "?"
        run = json.loads(proc.stdout).get("workflow_runs", [{}])[0]
        status = run.get("status", "?")
        conclusion = run.get("conclusion") or ""
        created = run.get("created_at", "?")
        age_min = ""
        try:
            from datetime import datetime

            created_dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            age_min = f", {int((time.time() - created_dt.timestamp()) / 60)} min pehle"
        except ValueError:
            pass
        return f"{status}{('/' + conclusion) if conclusion else ''}{age_min}"
    except Exception as exc:
        return f"check fail ({type(exc).__name__})"


def today_line(state: dict) -> str:
    today = state.get("today", {})
    posted = sum((today.get("posted") or {}).values())
    failed = sum((today.get("failed") or {}).values())
    draft = sum((today.get("draft") or {}).values())
    try:
        import works

        planned = sum(round(86400 / w.interval_seconds, 1) for w in works.CATALOG)
    except Exception:
        planned = 0
    return f"posted {posted} / failed {failed} / draft {draft}" + (f" (planned ~{planned:g})" if planned else "")


def missed_line(state: dict) -> str:
    try:
        import works

        last_run = state.get("last_run", {})
        now = time.time()
        missed = []
        for work in works.CATALOG:
            interval = work.interval_seconds or 0
            if interval <= 0:
                continue
            last = last_run.get(work.name, 0)
            if last and now - last > interval * 1.5:
                missed.append(f"{work.name} ({int((now - last) / 3600)}h)")
            elif not last:
                missed.append(f"{work.name} (kabhi nahi)")
        if not missed:
            return "sab on-time ✅"
        return ", ".join(missed[:5]) + (f" +{len(missed) - 5} more" if len(missed) > 5 else "")
    except Exception:
        return "?"


def errors_line(limit_hours: int = 24) -> str:
    try:
        import errorbox

        cutoff = time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - limit_hours * 3600)
        )
        errs = [e for e in errorbox.load_errors(60) if e.get("ts", "") >= cutoff]
        if not errs:
            return f"koi error nahi ({limit_hours}h) ✅"
        top = {}
        for e in errs:
            top[e["work"]] = top.get(e["work"], 0) + 1
        worst = sorted(top.items(), key=lambda kv: -kv[1])[:3]
        return f"{len(errs)} total - " + ", ".join(f"{w} x{n}" for w, n in worst)
    except Exception:
        return "?"


def _gh_api(path: str):
    proc = subprocess.run(
        ["gh", "api", path], capture_output=True, text=True, timeout=30,
        env={**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "")},
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout).strip()[:120])
    return json.loads(proc.stdout)


def queued_count() -> int:
    try:
        data = _gh_api("repos/{owner}/{repo}/actions/runs?per_page=20")
        return sum(1 for r in data.get("workflow_runs", []) if r.get("status") == "queued")
    except Exception:
        return 0


def runs_24h_line() -> str:
    try:
        data = _gh_api("repos/{owner}/{repo}/actions/workflows/bot.yml/runs?per_page=30")
        cutoff = time.time() - 24 * 3600
        ok = fail = cancel = queued = 0
        for run in data.get("workflow_runs", []):
            created = run.get("created_at", "")
            try:
                from datetime import datetime

                ts = datetime.fromisoformat(created.replace("Z", "+00:00")).timestamp()
            except ValueError:
                continue
            if ts < cutoff:
                continue
            status = run.get("status")
            if status == "queued":
                queued += 1
            elif run.get("conclusion") == "success":
                ok += 1
            elif run.get("conclusion") == "failure":
                fail += 1
            elif run.get("conclusion") == "cancelled":
                cancel += 1
        line = f"{ok} ok / {fail} fail / {cancel} cancel (24h)"
        if queued:
            line += f" - ⚠️ {queued} QUEUED (stuck?)"
        if fail:
            line += " - 🔴 failures dekho"
        return line
    except Exception as exc:
        return f"check fail ({type(exc).__name__})"


def pages_line() -> str:
    try:
        import httpx

        owner_repo = os.environ.get("GITHUB_REPOSITORY", "")
        if not owner_repo:
            try:
                owner_repo = _gh_api("repos/{owner}/{repo}")["full_name"]
            except Exception:
                return "?"
        owner, name = owner_repo.split("/", 1)
        url = f"https://{owner}.github.io/{name}/"
        response = httpx.get(url, timeout=15, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code == 200:
            return f"live (HTTP 200) {url}"
        return f"⚠️ HTTP {response.status_code} - {url}"
    except Exception as exc:
        return f"check fail ({type(exc).__name__})"


def last_commit_line() -> str:
    try:
        data = _gh_api("repos/{owner}/{repo}")
        pushed = data.get("pushed_at", "")
        from datetime import datetime

        ts = datetime.fromisoformat(pushed.replace("Z", "+00:00")).timestamp()
        return f"{int((time.time() - ts) / 60)} min pehle"
    except Exception as exc:
        return f"check fail ({type(exc).__name__})"


def build_report(resurrected: bool = False) -> str:
    state = load_state()
    age = heartbeat_age(state)
    if age > STALE_SECONDS:
        alive = f"🚨 DEAD ({int(age // 3600)}h+ se koi run nahi)"
    else:
        alive = f"ALIVE (last run {int(age / 60)} min pehle)"
    ist = time.strftime("%d %b %I:%M %p", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    lines = [
        f"🐕 WATCHDOG REPORT — {ist} IST",
        "",
        f"🤖 Bot: {alive}",
        f"⚙️ Last Actions run: {last_action_run()}",
        f"🔁 Runs 24h: {runs_24h_line()}",
        f"⏳ Queued: {queued_count()}",
        f"📄 Pages: {pages_line()}",
        f"📦 Last commit: {last_commit_line()}",
        f"📊 Aaj: {today_line(state)}",
        f"⏰ Missed: {missed_line(state)}",
        f"❌ Errors 24h: {errors_line()}",
    ]
    if resurrected:
        lines.append("⚡ RESURRECTED - mara hua bot khud zinda kar diya is run me")
    return "\n".join(lines)


def send_telegram(text: str) -> bool:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    chat = os.environ.get("CHAT_ID", "") or os.environ.get("TELEGRAM_CHANNEL_ID", "")
    if not token or not chat:
        print("telegram send skip (token/chat missing) - report sirf log me")
        print(text)
        return False
    try:
        import httpx

        response = httpx.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={
                "chat_id": chat,
                "text": text[:4000],
                "disable_web_page_preview": True,
            },
            timeout=30,
        )
        if response.status_code != 200:
            print("telegram send fail:", response.status_code, response.text[:150])
            return False
        return True
    except Exception as exc:
        print(f"telegram send error: {type(exc).__name__}: {exc}")
        return False


def record_error(detail: str) -> None:
    try:
        import errorbox

        errorbox.record_error(
            "watchdog", detail, heal="bot run khud dispatch kar diya - resurrect ho gaya"
        )
    except Exception:
        pass


def resurrect() -> bool:
    env = {**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "")}
    proc = subprocess.run(
        ["gh", "workflow", "run", "bot.yml", "--ref", BRANCH],
        capture_output=True,
        text=True,
        timeout=60,
        env=env,
    )
    print("dispatch:", proc.returncode, (proc.stderr or proc.stdout).strip()[:200])
    return proc.returncode == 0


def commit_error() -> None:
    subprocess.run(["git", "add", "state/errors.jsonl"], capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "watchdog: bot dead - resurrect dispatched"],
        capture_output=True,
    )
    subprocess.run(["git", "push"], capture_output=True, timeout=120)


def main() -> int:
    state = load_state()
    age = heartbeat_age(state)
    dead = age > STALE_SECONDS
    if dead:
        hours = int(age // 3600)
        record_error(f"bot {hours}h+ se DEAD (heartbeat stale) - schedule skip hua ya run fail hua")
        commit_error()
    report = build_report(resurrected=False)
    if dead:
        ok = resurrect()
        report += "\n⚡ RESURRECTED - bot run dispatch ho gaya" if ok else "\n❌ RESURRECT FAIL - manual dekho"
        print("WATCHDOG: bot resurrect", "OK" if ok else "FAIL")
    send_telegram(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
