import json
import os
import subprocess
import sys
import time

BRANCH = sys.argv[1] if len(sys.argv) > 1 else "main"
STALE_SECONDS = 7200
STATE_PATH = "state/state.json"
WATCHDOG_DIR = os.path.join("state", "watchdog")
MAX_SECTIONS = 40


def load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return {}


def heartbeat_age(state: dict) -> float | None:
    hb = state.get("heartbeat", 0)
    if not hb:
        return None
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
            interval = works.effective_interval(work) or 0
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
        env={**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "") or os.environ.get("GH_TOKEN", "")},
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
        elif ok == 0:
            line += " - 🔴 koi run success nahi hua"
        elif cancel >= 10 and fail == 0:
            line += " - ℹ️ cancels = 50-min timeout restarts (poke cycle, normal)"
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


def pending_line() -> str:
    try:
        path = os.path.join("state", "pending_manual.json")
        with open(path, encoding="utf-8") as handle:
            pend = json.load(handle)
        items = [i for i in pend.get("items", []) if i.get("status") != "done"]
        if not items:
            return "kuch pending nahi ✅"
        return f"{len(items)} pending (/reminders se list)"
    except FileNotFoundError:
        return "kuch pending nahi ✅"
    except Exception as exc:
        return f"check fail ({type(exc).__name__})"


def fails_line(limit_hours: int = 24) -> str:
    try:
        import errorbox

        cutoff = time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - limit_hours * 3600)
        )
        fail_kinds = ("produce_crash", "bridge_crash", "publish_fail", "draft_retry", "bank_publish_dupe")
        fails = [
            m for m in errorbox.load_messages(200)
            if m.get("type") in fail_kinds and m.get("ts", "") >= cutoff
        ]
        if not fails:
            return f"koi post fail nahi ({limit_hours}h) ✅"
        top = {}
        for m in fails:
            top[m.get("work", "?")] = top.get(m.get("work", "?"), 0) + 1
        worst = sorted(top.items(), key=lambda kv: -kv[1])[:4]
        return f"{len(fails)} fails - " + ", ".join(f"{w} x{n}" for w, n in worst)
    except Exception:
        return "?"


def build_report(resurrected: bool = False) -> str:
    state = load_state()
    age = heartbeat_age(state)
    if age is None:
        alive = "🚨 DEAD (koi heartbeat nahi - state file fresh/broken)"
    elif age > STALE_SECONDS:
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
        f"🔔 Pending manual: {pending_line()}",
    ]
    if resurrected:
        lines.append("⚡ RESURRECTED - mara hua bot khud zinda kar diya is run me")
    return "\n\n".join(lines)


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


def record_error(detail: str, heal: str = "agle watchdog run me dobara check hoga") -> None:
    try:
        import errorbox

        errorbox.record_error("watchdog", detail, heal=heal)
    except Exception:
        pass


def probe_problems() -> int:
    recorded = 0
    try:
        runs_line = runs_24h_line()
        if "\U0001f534" in runs_line:
            record_error(
                f"GitHub Actions 24h me failed runs: {runs_line}",
                heal="fail run ka log dekho - workflow error fix karo",
            )
            recorded += 1
    except Exception as exc:
        record_error(f"runs probe fail: {type(exc).__name__}: {str(exc)[:100]}")
    try:
        pages = pages_line()
        if not pages.startswith("live"):
            record_error(
                f"GitHub Pages down ya error: {pages}",
                heal="Pages deployment check karo - Settings > Pages",
            )
            recorded += 1
    except Exception as exc:
        record_error(f"pages probe fail: {type(exc).__name__}: {str(exc)[:100]}")
    try:
        queued = queued_count()
        if queued >= 3:
            record_error(
                f"{queued} workflow runs QUEUED stuck",
                heal="runner backlog - agle run me clear ho jayega",
            )
            recorded += 1
    except Exception as exc:
        record_error(f"queued probe fail: {type(exc).__name__}: {str(exc)[:100]}")
    return recorded


def save_report_file(report: str) -> str:
    today = time.strftime("%Y-%m-%d", time.gmtime())
    ist = time.strftime("%H:%M", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    try:
        os.makedirs(WATCHDOG_DIR, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(WATCHDOG_DIR, f"{today}.md")
    try:
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        first_nl = content.find("\n")
        header = content[:first_nl] if content.startswith("# ") else f"# \U0001f415 WATCHDOG TRACKER \u2014 {today}"
        rest = content[first_nl:] if content.startswith("# ") else ""
        sections = [s.rstrip() for s in rest.split("\n## ") if s.strip()]
    except OSError:
        header = f"# \U0001f415 WATCHDOG TRACKER \u2014 {today}"
        sections = []
    new_section = f"{ist} IST\n```\n{report}\n```"
    sections = sections[-(MAX_SECTIONS - 1):] + [new_section]
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n\n".join([header] + [f"## {s}" for s in sections]) + "\n")
    except OSError as exc:
        record_error(f"watchdog report write fail: {type(exc).__name__}: {str(exc)[:100]}")
    return path


def rebuild_bomb_file() -> str:
    try:
        import errorbox

        return errorbox.rebuild_daily_bomb_file()
    except Exception as exc:
        record_error(f"bomb file rebuild fail: {type(exc).__name__}: {str(exc)[:120]}")
        return ""


def commit_files() -> None:
    subprocess.run(
        ["git", "config", "user.email", "bot@sa-agents.local"],
        capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "sa-agents-bot"],
        capture_output=True,
    )
    subprocess.run(
        ["git", "add", WATCHDOG_DIR, "state/bombs", "state/errors.jsonl"],
        capture_output=True,
    )
    staged = subprocess.run(
        ["git", "diff", "--cached", "--quiet"], capture_output=True
    )
    if staged.returncode == 0:
        return
    commit = subprocess.run(
        ["git", "commit", "-m", "watchdog: 15-min report + bomb tracker update"],
        capture_output=True,
        text=True,
    )
    if commit.returncode != 0:
        record_error(f"watchdog commit fail: {(commit.stderr or commit.stdout or '')[:120]}")
        return
    rebase = subprocess.run(
        ["git", "pull", "--rebase", "origin", BRANCH],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if rebase.returncode != 0:
        record_error(f"watchdog rebase fail: {(rebase.stderr or '')[:120]} - report file commit nahi hua")
        return
    push = subprocess.run(
        ["git", "push", "origin", BRANCH],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if push.returncode != 0:
        record_error(f"watchdog push fail: {(push.stderr or '')[:120]} - 15-min report repo me nahi pahunchi")


def bot_run_active() -> bool:
    """R238 fix: koi bot run zinda hai to resurrect MAT karo.
    Root cause (timestamp forensics): naya dispatch purane running bot run ko
    cancel karta hai (GitHub dispatch behavior) - heartbeat kabhi complete
    nahi hota, aur 26-min guillotine loop banta hai. Guard: active run ho to
    dispatch skip - run ko complete hone do."""
    try:
        proc = subprocess.run(
            ["gh", "api", "repos/{owner}/{repo}/actions/workflows/bot.yml/runs?per_page=1"],
            capture_output=True, text=True, timeout=30,
            env={**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "") or os.environ.get("GH_TOKEN", "")},
        )
        if proc.returncode != 0:
            return False
        runs = json.loads(proc.stdout).get("workflow_runs", [])
        return any(r.get("status") in {"in_progress", "queued", "waiting", "pending"} for r in runs)
    except Exception:
        return False


def resurrect() -> bool:
    if bot_run_active():
        print("WATCHDOG: bot run already active - dispatch skip (run ko complete hone do)")
        return True
    env = {**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "") or os.environ.get("GH_TOKEN", "")}
    proc = subprocess.run(
        ["gh", "workflow", "run", "bot.yml", "--ref", BRANCH],
        capture_output=True,
        text=True,
        timeout=60,
        env=env,
    )
    print("dispatch:", proc.returncode, (proc.stderr or proc.stdout).strip()[:200])
    return proc.returncode == 0


def main() -> int:
    state = load_state()
    age = heartbeat_age(state)
    dead = age is None or age > STALE_SECONDS
    if dead:
        if age is None:
            record_error(
                "bot DEAD (koi heartbeat nahi - state file missing/broken)",
                heal="bot run khud dispatch kar diya - resurrect ho gaya",
            )
        else:
            hours = int(age // 3600)
            record_error(
                f"bot {hours}h+ se DEAD (heartbeat stale) - schedule skip hua ya run fail hua",
                heal="bot run khud dispatch kar diya - resurrect ho gaya",
            )
    try:
        probe_problems()
    except Exception as exc:
        record_error(f"probe_problems fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        bomb_path = rebuild_bomb_file()
    except Exception as exc:
        record_error(f"rebuild_bomb_file fail: {type(exc).__name__}: {str(exc)[:120]}")
        bomb_path = ""
    try:
        report = build_report(resurrected=False)
    except Exception as exc:
        record_error(f"watchdog build_report fail: {type(exc).__name__}: {str(exc)[:120]}")
        report = f"🐕 WATCHDOG REPORT (partial - build_report fail: {type(exc).__name__})"
    if bomb_path:
        report += f"\n\U0001f4a3 Bomb tracker: {bomb_path} (abhi update hua)"
    if dead:
        try:
            ok = resurrect()
        except Exception as exc:
            record_error(f"resurrect fail: {type(exc).__name__}: {str(exc)[:120]}", heal="gh workflow dispatch manually check karo")
            ok = False
        report += "\n\u26a1 RESURRECTED - bot run dispatch ho gaya" if ok else "\n\u274c RESURRECT FAIL - manual dekho"
        print("WATCHDOG: bot resurrect", "OK" if ok else "FAIL")
    try:
        path = save_report_file(report)
        print("report file:", path)
        commit_files()
    except Exception as exc:
        print(f"report file/commit fail: {type(exc).__name__}: {exc}")
        record_error(f"watchdog file/commit fail: {type(exc).__name__}: {str(exc)[:120]}")
    status_bound = False
    try:
        import router

        chat_fallback = os.environ.get("CHAT_ID", "") or os.environ.get("TELEGRAM_CHANNEL_ID", "")
        status_bound = router.get_route("status") is not None
        if router.get_route("errors") is not None:
            error_section = f"🔧 SYSTEM ERRORS\n\n❌ Errors 24h: {errors_line()}"
            router.send_lane("errors", error_section, fallback_chat=chat_fallback)
        if router.get_route("fails") is not None:
            fails_section = f"💥 POST FAILS\n\n{fails_line()}"
            router.send_lane("fails", fails_section, fallback_chat=chat_fallback)
        if status_bound:
            router.send_lane("status", report, fallback_chat=chat_fallback)
            print("watchdog: status lane pe bhej diya (owner chat skip)")
    except Exception as exc:
        print(f"router lane send skip: {type(exc).__name__}: {exc}")
    if not status_bound and not send_telegram(report):
        record_error(
            "watchdog 15-min report TELEGRAM SEND FAIL - report file me hai par tumhare paas nahi pahunchi",
            heal="TELEGRAM_BOT_TOKEN / CHAT_ID secrets aur Telegram API status check karo",
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
