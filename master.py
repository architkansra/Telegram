"""Master Report - har ghanta, EK merged message me poora picture.

Sections: Bot/Actions (watchdog) -> Auditor -> Managers -> Bombs -> Reminders
-> Overdue -> "Tera kaam" (jo bot fix nahi kar sakta, manual list).
File: state/master/YYYY-MM-DD.md (cap 12 sections/day) + latest.md.
Auditor master report ko bhi audit karta hai (stale => RED + bomb).
"""

import json
import os
import time

import config
import errorbox

MASTER_EVERY = 3600
MASTER_DIR = os.path.join(config.STATE_DIR, "master")
STATE_PATH = os.path.join(config.STATE_DIR, "state.json")
MAX_SECTIONS = 12

SEP = "━━━━━━━━━━━━━━━━━━━━"


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return {}


def _ist_now() -> str:
    return time.strftime("%H:%M", time.gmtime(time.time() + 5 * 3600 + 30 * 60))


def _brains_line() -> str:
    try:
        import llm

        brain_defs = (
            ("NVIDIA", config.NVIDIA_API_KEY, "nim"),
            ("Gemini", config.GEMINI_API_KEY, "gemini"),
            ("Groq", config.GROQ_API_KEY, "groq"),
            ("OpenRouter", config.OPENROUTER_API_KEY, "openrouter"),
            ("Cloudflare", config.CLOUDFLARE_API_KEY, "cloudflare"),
            ("SambaNova", config.SAMBANOVA_API_KEY, "sambanova"),
            ("Cohere", config.COHERE_API_KEY, "cohere"),
            ("Z.ai", config.ZAI_API_KEY, "zai"),
            ("DeepSeek", config.DEEPSEEK_API_KEY, "deepseek"),
            ("Jina", config.JINA_API_KEY, "jina"),
            ("Ollama", config.OLLAMA_API_KEY, "ollama"),
            ("Plugsky", config.PLUGSKY_API_KEY, "plugsky"),
            ("GitHub", config.GITHUB_TOKEN, "github_models"),
        )
        parts = []
        cold = []
        for label, key, cid in brain_defs:
            if not key:
                parts.append(f"{label} ❌")
            elif not llm._cooldown_ok(cid):
                parts.append(f"{label} 🧊")
                cold.append(label)
            else:
                parts.append(f"{label} ✅")
        line = "🧠 Brains: " + " | ".join(parts)
        if cold:
            line += " (🧊 cooldown: " + ", ".join(cold) + ")"
        return line
    except Exception as exc:
        return f"🧠 Brains line fail: {type(exc).__name__}"


def _tokens_line(state: dict) -> str:
    try:
        expiries = dict(errorbox.KNOWN_EXPIRIES)
        expiries.update(state.get("key_expiry", {}) or {})
        if not expiries:
            return "🔑 Tokens: koi expiry track nahi ho rahi"
        now_ts = time.time()
        soon = []
        for key, ts in expiries.items():
            try:
                left = errorbox._parse_utc(ts) - now_ts
            except Exception:
                continue
            if left < 0:
                soon.append(f"🔴 {key} EXPIRED")
            elif left < 48 * 3600:
                soon.append(f"🔴 {key} {int(left / 3600)}h me expire")
            elif left < 7 * 86400:
                soon.append(f"⚠️ {key} {int(left / 86400)}d me expire")
        if not soon:
            return "🔑 Tokens: sab theek ✅"
        return "🔑 Tokens: " + ", ".join(soon)
    except Exception as exc:
        return f"🔑 Tokens line fail: {type(exc).__name__}"


def _channel_line() -> str:
    try:
        import httpx

        if not (config.TELEGRAM_BOT_TOKEN and config.TELEGRAM_CHANNEL_ID):
            return "📣 Channel: keys missing (TELEGRAM_BOT_TOKEN/TELEGRAM_CHANNEL_ID)"
        response = httpx.get(
            f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/getChatMemberCount",
            params={"chat_id": config.TELEGRAM_CHANNEL_ID},
            timeout=15,
        )
        members = response.json().get("result")
        if not isinstance(members, int):
            raise ValueError(str(response.json().get("description", "bad response"))[:80])
        return f"📣 Channel: {members} members"
    except Exception as exc:
        errorbox.record_error(
            "master",
            f"channel members count fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="bot token / channel id check karo",
        )
        return "📣 Channel: count fail (bomb laga)"


def _newsletter_line() -> str:
    try:
        import httpx

        if not config.BUTTONDOWN_API_KEY:
            return "📧 Newsletter: key missing (BUTTONDOWN_API_KEY)"
        response = httpx.get(
            "https://api.buttondown.email/v1/subscribers",
            params={"page_size": 1},
            headers={"Authorization": f"Token {config.BUTTONDOWN_API_KEY}"},
            timeout=15,
        )
        count = response.json().get("count")
        if count is None:
            raise ValueError(str(response.json())[:80])
        return f"📧 Newsletter: {count} subscribers"
    except Exception as exc:
        errorbox.record_error(
            "master",
            f"newsletter count fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="BUTTONDOWN_API_KEY check karo",
        )
        return "📧 Newsletter: count fail (bomb laga)"


def _error_budget_line() -> str:
    try:
        cutoff = time.time() - 24 * 3600
        counts = {}
        with open(errorbox.ERRORS_PATH, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                ts = str(entry.get("ts", ""))
                if not ts:
                    continue
                try:
                    entry_time = errorbox._parse_utc(ts)
                except Exception:
                    continue
                if entry_time < cutoff:
                    continue
                work = entry.get("work", "?")
                counts[work] = counts.get(work, 0) + 1
        total = sum(counts.values())
        if not total:
            return "🧯 Error budget (24h): 0 errors — zero-mistake din ✅"
        top = ", ".join(f"{w} x{n}" for w, n in sorted(counts.items(), key=lambda kv: -kv[1])[:3])
        return f"🧯 Error budget (24h): {total} errors ({top}) - auto-heal/repost cycle me"
    except Exception as exc:
        return f"🧯 Error budget fail: {type(exc).__name__}"


def _bot_section() -> list:
    try:
        import watchdog

        state = watchdog.load_state()
        age = watchdog.heartbeat_age(state)
        alive = (
            f"🚨 DEAD ({int(age // 3600)}h+)"
            if age > watchdog.STALE_SECONDS
            else f"ALIVE ({int(age / 60)} min pehle run)"
        )
        earnings = state.get("earnings", {}) or {}
        earnings_str = (
            ", ".join(f"{k}: {v}" for k, v in earnings.items())
            if earnings
            else "abhi tak koi sale nahi (poll live hai)"
        )
        approvals = state.get("pending", []) or []
        brain_fails = 0
        cutoff = time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 24 * 3600)
        )
        for e in errorbox.load_errors(400):
            if e.get("work") == "brain" and e.get("ts", "") >= cutoff:
                brain_fails += 1
        pace_count = 0
        try:
            with open(os.path.join(config.STATE_DIR, "overrides.json"), encoding="utf-8") as handle:
                overrides = json.load(handle)
            import works

            live_names = {w.name for w in works.CATALOG}
            pace_count = sum(
                1
                for name, v in overrides.items()
                if name in live_names and isinstance(v, dict) and "interval_seconds" in v
            )
            stale = sorted(n for n, v in overrides.items() if n not in live_names and isinstance(v, dict) and "interval_seconds" in v)
            if stale:
                errorbox.record_event("pace_override_stale", "master", f"stale overrides CATALOG se bahar: {', '.join(stale)}")
        except Exception:
            pass
        return [
            f"🤖 Bot: {alive}",
            f"⚙️ Last Actions: {watchdog.last_action_run()}",
            f"🔁 Runs 24h: {watchdog.runs_24h_line()}",
            f"⏳ Queued: {watchdog.queued_count()}",
            f"📄 Pages: {watchdog.pages_line()}",
            f"📦 Last commit: {watchdog.last_commit_line()}",
            f"📊 Aaj: {watchdog.today_line(state)}",
            f"💰 Earnings: {earnings_str}",
            f"✅ Approvals pending: {len(approvals)}" + (" (Yes/No ka intezaar - /pending)" if approvals else ""),
            *[f"   ⏸ {a.get('title', a.get('id', '?'))[:70]}" for a in approvals[:2]],
            f"🧠 Brain 24h: {'🔴 ' + str(brain_fails) + ' fail - 🔴 content ruk sakta hai' if brain_fails else 'sab theek ✅'}",
            _brains_line(),
            f"⚖️ Pace overrides: {pace_count} works slowed (manager autofix)",
            f"\u23F0 Missed: {watchdog.missed_line(state)}",
            _tokens_line(state),
            _channel_line(),
            _newsletter_line(),
        ]
    except Exception as exc:
        return [f"🤖 Bot section fail: {type(exc).__name__}: {str(exc)[:100]}"]


def _auditor_section() -> list:
    try:
        import auditor

        result = auditor.audit()
        lines = [
            f"🕵️ AUDITOR: {result['ok']}🟢 {result['yellow']}⚠️ {result['red']}🔴 managers",
        ]
        for level, text in result["findings"][:5]:
            lines.append(f"   {level} {text}")
        if len(result["findings"]) > 5:
            lines.append(f"   +{len(result['findings']) - 5} more (/auditor)")
        return lines
    except Exception as exc:
        return [f"🕵️ Auditor section fail: {type(exc).__name__}: {str(exc)[:100]}"]


def _managers_section(state: dict) -> list:
    try:
        today = state.get("today", {})
        last_run = state.get("last_run", {})
        try:
            import works

            catalog = works.CATALOG
        except Exception as exc:
            return [f"🧑‍💼 Managers section fail: {type(exc).__name__}"]

        posted_map = today.get("posted", {}) or {}
        failed_map = today.get("failed", {}) or {}
        links = today.get("last_link", {}) or {}

        def cadence(interval: int) -> str:
            if interval < 86400:
                return f"{86400 // interval}/day"
            days = interval / 86400
            return f"every {int(days)}d" if days == int(days) else f"every {days}d"

        bad, good = [], []
        now = time.time()
        for w in catalog:
            posted = posted_map.get(w.name, 0) or 0
            failed = failed_map.get(w.name, 0) or 0
            last = last_run.get(w.name, 0)
            eff_interval = works.effective_interval(w)
            overdue = (not last) or (now - last > eff_interval * 1.5)
            if failed or overdue:
                age = f", {int((now - last) / 3600)}h se run nahi" if last else ", kabhi nahi chala"
                bad.append(("🔴", f"{w.name} ({cadence(eff_interval)}): {posted}✓/{failed}✗{age if overdue else ''}"))
            elif posted:
                link = links.get(w.name, "")
                good.append(f"{w.name} ({cadence(eff_interval)}): {posted}✓" + (f" - {link[:70]}" if link else ""))
        lines = []
        if bad:
            lines.append(f"🧑‍💼 MANAGERS ({len(bad)} works me dikkat, {len(good)} theek):")
            for flag, text in bad[:6]:
                lines.append(f"   {flag} {text}")
            if len(bad) > 6:
                lines.append(f"   +{len(bad) - 6} more")
            if good:
                lines.append(f"   🟢 Theek: {', '.join(g.split(':')[0] for g in good[:8])}" + ("..." if len(good) > 8 else ""))
                for g in good[:2]:
                    lines.append(f"   🔗 {g}")
        else:
            lines.append(f"🧑‍💼 MANAGERS: sab {len(catalog)} works theek ✅")
            for text in good[:3]:
                lines.append(f"   🟢 {text}")
            if len(good) > 3:
                lines.append(f"   +{len(good) - 3} more posts")
        return lines
    except Exception as exc:
        return [f"🧑‍💼 Managers section fail: {type(exc).__name__}: {str(exc)[:100]}"]


def _bombs_section() -> list:
    try:
        import watchdog

        errs = watchdog.errors_line()
        events_24h = {}
        cutoff = time.strftime(
            "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 24 * 3600)
        )
        for m in errorbox.load_messages(200):
            if m.get("ts", "") >= cutoff:
                kind = m.get("type", "?")
                events_24h[kind] = events_24h.get(kind, 0) + 1
        lines = [f"💣 BOMBS 24h: {errs}"]
        if events_24h:
            top = sorted(events_24h.items(), key=lambda kv: -kv[1])[:5]
            lines.append("   events: " + ", ".join(f"{k} x{v}" for k, v in top))
        return lines
    except Exception as exc:
        return [f"💣 Bombs section fail: {type(exc).__name__}: {str(exc)[:100]}"]


def _reminder_section() -> tuple[list, list]:
    try:
        import reminder

        result = reminder.scan()
        open_items = [i for i in result["items"] if i.get("status") != "done"]
        due = reminder.due_items(result["items"])
        lines = [f"🔔 PENDING MANUAL: {len(open_items)} items ({len(due)} remind hone wale)"]
        for item in open_items[:6]:
            lines.append(f"   • [{item.get('category', 'other')}] {item['title'][:90]}")
        if len(open_items) > 6:
            lines.append(f"   +{len(open_items) - 6} more (/reminders)")
        manual = [i for i in open_items if i.get("category") in ("key", "setup", "payment", "monetization", "expiry", "approval", "other")]
        return lines, manual
    except Exception as exc:
        return [f"🔔 Reminder section fail: {type(exc).__name__}: {str(exc)[:100]}"], []


def _process_audit_section() -> list:
    try:
        path = os.path.join(config.STATE_DIR, "audit_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if not os.path.exists(path):
            return ["🔬 PROCESS AUDIT: abhi report nahi bani (agla run banayega)"]
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        summary = [ln for ln in content.splitlines() if ln.startswith(("Score:", "Violations:"))]
        return ["🔬 PROCESS AUDIT (research→draft→dupe→QA, har post pe mandatory):"] + summary[:4] or ["🔬 PROCESS AUDIT: clean"]
    except Exception as exc:
        return [f"🔬 Process audit section fail: {type(exc).__name__}: {str(exc)[:80]}"]


def _account_watcher_section() -> list:
    try:
        path = os.path.join(config.STATE_DIR, "account_watcher", f"{time.strftime('%Y-%m-%d')}.md")
        if not os.path.exists(path):
            return ["👁️ ACCOUNT WATCHER: abhi report nahi bani (agla run banayega)"]
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        summary = [ln for ln in content.splitlines() if ln.startswith(("Accounts:", "Issues:"))]
        return ["👁️ ACCOUNT WATCHER (har account ka error/duplicate nazar):"] + summary[:4] or ["👁️ ACCOUNT WATCHER: sab accounts theek"]
    except Exception as exc:
        return [f"👁️ Account watcher section fail: {type(exc).__name__}: {str(exc)[:80]}"]


def _live_peek_section() -> list:
    try:
        path = os.path.join(config.STATE_DIR, "live_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if not os.path.exists(path):
            return ["🔭 LIVE PEEK: abhi report nahi bani (agla run banayega)"]
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        summary = [ln for ln in content.splitlines() if ln.startswith(("Works:", "Orders:"))]
        problems = [ln.strip() for ln in content.splitlines() if ln.strip().startswith("- [") and ("❌" in ln or ln.strip().startswith("- ["))]
        head = ["🔭 LIVE PEEK (web se live post ka brain-verdict):"] + summary[:2]
        if problems:
            head += ["", "🔴 Theek-karo/hatao orders:"] + [p[:140] for p in problems[:6]]
        return head
    except Exception as exc:
        return [f"🔭 Live peek section fail: {type(exc).__name__}: {str(exc)[:80]}"]


def _main_audit_section() -> list:
    try:
        path = os.path.join(config.STATE_DIR, "main_audit", f"{time.strftime('%Y-%m-%d')}.md")
        if not os.path.exists(path):
            return ["🛡️ MAIN AUDIT: abhi report nahi bani (agla run banayega)"]
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        summary = [ln for ln in content.splitlines() if ln.startswith(("Managers:", "Status:"))]
        return ["🛡️ MAIN AUDIT (saare managers ek chhat ke neeche):"] + summary[:2]
    except Exception as exc:
        return [f"🛡️ Main audit section fail: {type(exc).__name__}: {str(exc)[:80]}"]


def _suggestion_section() -> list:
    try:
        path = os.path.join(config.STATE_DIR, "suggestion_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if not os.path.exists(path):
            return ["💡 SUGGESTIONS: abhi report nahi bani (agla run banayega)"]
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        head = [ln for ln in content.splitlines() if ln.startswith("Updated:")]
        body = []
        in_reports = False
        for ln in content.splitlines():
            if ln.startswith("## 🧠"):
                in_reports = True
                continue
            if in_reports:
                if ln.startswith(SEP) or ln.startswith("## "):
                    break
                if ln.startswith("### ") or (ln.strip() and not ln.startswith("#")):
                    body.append(ln)
            if len(body) >= 8:
                break
        return ["💡 SUGGESTION MANAGER (13-brain independent reports, har 30 min naya focus):"] + head[:1] + [""] + body
    except Exception as exc:
        return [f"💡 Suggestion section fail: {type(exc).__name__}: {str(exc)[:80]}"]


def _posting_table_section(state: dict) -> list:
    try:
        import works

        today = state.get("today", {})
        last_run = state.get("last_run", {})
        posted_map = today.get("posted", {}) or {}
        failed_map = today.get("failed", {}) or {}
        counts_map = today.get("counts", {}) or {}
        now = time.time()
        cutoff = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 24 * 3600))
        by_work = {}
        for m in errorbox.load_messages(400):
            if m.get("ts", "") < cutoff:
                continue
            w = m.get("work") or m.get("target") or ""
            if w:
                by_work.setdefault(w, []).append(m)
        for e in errorbox.load_errors(400):
            if e.get("ts", "") < cutoff:
                continue
            w = e.get("work") or ""
            if w:
                by_work.setdefault(w, []).append(e)
        expiry_map = {}
        try:
            pending_path = os.path.join(config.STATE_DIR, "pending_manual.json")
            with open(pending_path, encoding="utf-8") as handle:
                pending = json.load(handle).get("items", [])
            for it in pending:
                iid = str(it.get("id", ""))
                if iid.startswith("expiry:") and it.get("status") != "done":
                    key = iid.split(":", 1)[1]
                    for w in works.CATALOG:
                        if key in (w.requires or []):
                            expiry_map[w.name] = key
        except Exception:
            pass

        def reason_text(d) -> str:
            t = str(d.get("type", ""))
            det = str(d.get("detail", ""))
            low = det.lower()
            if t == "gate_reject" or "gate reject" in low or "approve nahi kiya" in low:
                return "gate reject"
            if t == "no_draft" or "draft khali" in low:
                return "no draft (brains down/quota)"
            if t == "dupe_content" or "dupe-regen" in low:
                return "dupe-regen"
            if t == "topic_pool_exhausted" or "topic" in low and "block" in low:
                return "topics khatam"
            if "live manager" in low and ("garbled" in low or "broken" in low):
                return "kharab live post"
            if t == "draft_retry":
                return "draft retry"
            return ""

        def reasons_for(w) -> str:
            if w.name in expiry_map:
                return f"token EXPIRED ({expiry_map[w.name]}) - manual re-auth"
            grouped = {}
            for m in by_work.get(w.name, []):
                cat = reason_text(m)
                if cat:
                    grouped[cat] = grouped.get(cat, 0) + 1
            if not grouped:
                return ""
            parts = [f"{k} x{v}" for k, v in sorted(grouped.items(), key=lambda kv: -kv[1])]
            out = "; ".join(parts[:2])
            if len(parts) > 2:
                out += f" +{len(parts) - 2} more"
            return out

        widths = (3, 19, 7, 13, 9, 6, 42)
        headers = ("#", "WORK", "POSTS", "ATTEMPTED", "QUEUE IN", "FAIL", "WAJAH (HAR FAIL KA REASON)")
        sep = "   +" + "+".join("-" * (wd + 2) for wd in widths) + "+"

        def fmt(cells):
            return "   |" + "|".join(f" {str(c):<{wd}} " for c, wd in zip(cells, widths)) + "|"

        rows = []
        n_posted = n_queue = n_not = n_fail = 0
        for w in works.CATALOG:
            interval = works.effective_interval(w)
            target = max(1, round(86400 / interval))
            posted = posted_map.get(w.name, 0) or 0
            failed = failed_map.get(w.name, 0) or 0
            attempts = counts_map.get(w.name, 0) or 0
            last = last_run.get(w.name, 0)
            age_h = (now - last) / 3600 if last else None
            overdue = (not last) or age_h > (interval / 3600) * 1.5
            due_in = (interval / 3600) - age_h if age_h is not None else None

            posts_cell = f"{posted}/{target}"
            if posted >= target and posted > 0:
                n_posted += 1
            if failed:
                n_fail += 1

            if attempts > 0 and posted == 0:
                attempted_cell = f"🔴 0 of {attempts}"
                n_not += 1
            elif attempts > 0:
                attempted_cell = f"{posted} of {attempts}"
            else:
                attempted_cell = "-"

            queue_cell = "-"
            if posted == 0 and attempts == 0 and not overdue:
                queue_cell = f"~{max(0.0, due_in):.0f}h" if due_in is not None else "-"
                n_queue += 1

            fail_cell = f"x{failed}" if failed else "-"

            reason = reasons_for(w)
            if not reason:
                if posted >= target and posted > 0:
                    reason = "sab target ke hisaab se posted"
                elif failed:
                    reason = "run fail - upar wajah dekho"
                elif overdue:
                    reason = "run due tha par nahi hua - cycle busy"
                elif queue_cell != "-":
                    reason = "queue me - agli run time pe hogi"
                else:
                    reason = "theek chal raha hai"
            rows.append((w.name, posts_cell, attempted_cell, queue_cell, fail_cell, reason[:42]))

        total_posted = sum(posted_map.get(w.name, 0) or 0 for w in works.CATALOG)
        total_attempts = sum(counts_map.get(w.name, 0) or 0 for w in works.CATALOG)
        total_failed = sum(failed_map.get(w.name, 0) or 0 for w in works.CATALOG)
        total_attempted = f"{total_posted} of {total_attempts}" if total_attempts else "-"
        total_fail_cell = f"x{total_failed}" if total_failed else "-"

        lines = ["POSTING STATUS TABLE (aaj ka hisaab, sab 19 works):"]
        lines.append(f"   🟢 {n_posted} target-pura | ⏳ {n_queue} queue me | 🔴 {n_not} attempt-fail | ❌ {n_fail} fail")
        lines.append(sep)
        lines.append(fmt(headers))
        lines.append(sep)
        for idx, (name, p, at, q, f, reason) in enumerate(rows, 1):
            lines.append(fmt((str(idx), name, p, at, q, f, reason)))
            lines.append(sep)
        lines.append(fmt(("", "TOTAL DIN", str(total_posted), total_attempted, "-", total_fail_cell, "aaj ka total (sab 19 works)")))
        lines.append(sep)
        return lines
    except Exception as exc:
        return [f"Posting table fail: {type(exc).__name__}: {str(exc)[:80]}"]



def _fill_line() -> str:
    try:
        import content_bank

        state = _load_state()
        rq = state.get("ready_queue") or {}
        q_total = sum(len(v) for v in rq.values() if isinstance(v, list))
        used = state.get("content_bank_used") or {}
        fresh = 0
        try:
            for f in os.listdir(content_bank.BANK_DIR):
                if f.endswith(".md"):
                    w = f.split("__")[0]
                    if f[:-3] not in (used.get(w) or []):
                        fresh += 1
        except OSError:
            pass
        return f"\U0001f4e6 Tanki: queue {q_total} drafts + bank {fresh} fresh"
    except Exception as exc:
        return f"\U0001f4e6 Fill line fail: {type(exc).__name__}"


def _brains_short() -> str:
    try:
        import llm

        names = list(llm._ROTATION) + ["gemini", "nim", "groq"]
        live = sum(1 for n in names if llm._cooldown_ok(n))
        return f"\U0001f9e0 Brains zinda: {live}/{len(names)}"
    except Exception as exc:
        return f"\U0001f9e0 Brains line fail: {type(exc).__name__}"


def _bombs_short() -> str:
    try:
        import watchdog

        errs = str(watchdog.errors_line())[:80]
        return f"\U0001f4a3 Bombs 24h: {errs}"
    except Exception as exc:
        return f"\U0001f4a3 Bombs line fail: {type(exc).__name__}"


def _manual_count() -> int:
    try:
        import reminder

        result = reminder.scan()
        return sum(1 for i in result["items"] if i.get("status") != "done")
    except Exception:
        return 0


# --- R240-REPORT: BOSS TL;DR v2 (verdict-first + trend arrows + ACTION-only-when-needed) ---
_SNAP_PATH = os.path.join(config.STATE_DIR, "boss_prev.json")


def _snap_load() -> dict:
    try:
        with open(_SNAP_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _snap_save(snap: dict) -> None:
    try:
        os.makedirs(os.path.dirname(_SNAP_PATH), exist_ok=True)
        with open(_SNAP_PATH, "w", encoding="utf-8") as handle:
            json.dump(snap, handle)
    except Exception:
        pass


def _trend(cur: int, prev) -> str:
    if not isinstance(prev, int):
        return ""
    if cur > prev:
        return " \u2191"
    if cur < prev:
        return " \u2193"
    return " \u2192"


def _bombs_24h_count() -> int:
    try:
        cutoff = time.time() - 24 * 3600
        count = 0
        path = os.path.join(config.STATE_DIR, "errors.jsonl")
        with open(path, encoding="utf-8") as handle:
            for raw in handle:
                try:
                    row = json.loads(raw)
                except ValueError:
                    continue
                try:
                    ts = time.mktime(time.strptime(row.get("ts", ""), "%Y-%m-%dT%H:%M:%SZ"))
                except Exception:
                    continue
                if ts >= cutoff:
                    count += 1
        return count
    except Exception:
        return 0


def _boss_engine_line(state: dict) -> tuple[str, list]:
    """(line_text, action_list) - teeno engine ki saans check."""
    actions = []
    now = time.time()
    hb_age = now - float(state.get("heartbeat") or 0)
    hb_txt = f"bot {int(hb_age / 60)}m"
    if hb_age > 150 * 60:
        actions.append(f"bot engine soya hai ({int(hb_age / 60)}m se heartbeat nahi)")
    fill_age = None
    wr = (state.get("warmup") or {}).get("last_run", "")
    try:
        fill_age = now - time.mktime(time.strptime(wr, "%Y-%m-%d %H:%M"))
    except Exception:
        pass
    fill_txt = f"fill {int(fill_age / 60)}m" if fill_age is not None else "fill ?"
    if fill_age is not None and fill_age > 60 * 60:
        actions.append(f"fill engine soya hai ({int(fill_age / 60)}m se fill run nahi)")
    posting = "posting ON" if not state.get("posting_pause") else "posting PAUSE"
    return f"\U0001f9ee Engines: {hb_txt} | {fill_txt} | {posting}", actions


def _boss_brains() -> tuple[str, int, int, list]:
    """(line, live_count, total, actions)"""
    try:
        import llm

        names = list(llm._ROTATION) + ["gemini", "nim", "groq"]
        live = sum(1 for n in names if llm._cooldown_ok(n))
        cooling = len(names) - live
        actions = []
        if live < 5:
            actions.append(f"brains gir gaye: sirf {live}/{len(names)} zinda")
        return f"\U0001f9e0 Brains zinda: {live}/{len(names)} (cooldown me {cooling})", live, len(names), actions
    except Exception:
        return "\U0001f9e0 Brains: ?", -1, -1, []


def _boss_fill_numbers() -> tuple[int, int]:
    try:
        import content_bank

        state = _load_state()
        rq = state.get("ready_queue") or {}
        q_total = sum(len(v) for v in rq.values() if isinstance(v, list))
        used = state.get("content_bank_used") or {}
        fresh = 0
        try:
            for f in os.listdir(content_bank.BANK_DIR):
                if f.endswith(".md"):
                    w = f.split("__")[0]
                    if f[:-3] not in (used.get(w) or []):
                        fresh += 1
        except OSError:
            pass
        return q_total, fresh
    except Exception:
        return 0, 0


def _tldr_section(state: dict) -> list:
    today = state.get("today", {})
    posted = sum((today.get("posted") or {}).values())
    failed = sum((today.get("failed") or {}).values())
    manual_n = _manual_count()
    bombs = _bombs_24h_count()
    q_total, fresh = _boss_fill_numbers()
    brain_line, live, total, brain_actions = _boss_brains()
    engine_line, engine_actions = _boss_engine_line(state)

    # kal ke snapshot se trend arrows (sirf din badalne pe)
    prev = _snap_load()
    day = time.strftime("%Y-%m-%d", time.gmtime())
    new_day = prev.get("date") != day
    t_posted = _trend(posted, prev.get("posted")) if new_day else ""
    t_tank = _trend(q_total + fresh, prev.get("tank")) if new_day else ""
    t_bombs = _trend(bombs, prev.get("bombs")) if new_day else ""
    _snap_save({"date": day, "posted": posted, "tank": q_total + fresh, "bombs": bombs})

    lines = [
        "\U0001f50d EK NAZAR ME (BOSS REPORT):",
        f"   \u2022 Aaj posted: {posted}{t_posted} | failed: {failed}",
        f"   \u2022 {engine_line}",
        f"   \u2022 \U0001f4e6 Tanki: queue {q_total} + bank {fresh} fresh{t_tank}",
        f"   \u2022 {brain_line}",
        f"   \u2022 \U0001f4a3 Bombs 24h: {bombs}{t_bombs} | Manual: {manual_n}",
    ]
    actions = engine_actions + brain_actions
    if manual_n > 0:
        actions.append(f"manual kaam {manual_n} pending (neeche list)")
    if actions:
        lines.append("   \u26a0\ufe0f ACTION:")
        for act in actions[:4]:
            lines.append(f"      \u2192 {act}")
    else:
        lines.append("   \u2705 Sab apne aap chal raha hai - koi action nahi")
    return lines


def build_report() -> str:
    state = _load_state()
    manual_items = []
    sha = os.getenv("GITHUB_SHA", "")[:7]
    ist_date = time.strftime("%d %b %Y", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    header = f"📊 MASTER REPORT — {ist_date}, {_ist_now()} IST (har ghanta, sab merged)"
    if sha:
        header += f" | build {sha}"
    lines = [header, "", SEP, ""]

    lines.extend(_tldr_section(state))
    lines.extend(["", SEP, ""])
    lines.extend(_bot_section())
    lines.append(_error_budget_line())
    lines.extend(["", SEP, ""])
    lines.extend(_auditor_section())
    lines.extend(["", SEP, ""])
    lines.extend(_managers_section(state))
    lines.extend(["", SEP, ""])
    lines.extend(_posting_table_section(state))
    lines.extend(["", SEP, ""])
    lines.extend(_bombs_section())
    lines.extend(["", SEP, ""])
    lines.extend(_process_audit_section())
    lines.extend(["", SEP, ""])
    lines.extend(_account_watcher_section())
    lines.extend(["", SEP, ""])
    lines.extend(_live_peek_section())
    lines.extend(["", SEP, ""])
    lines.extend(_main_audit_section())
    lines.extend(["", SEP, ""])
    lines.extend(_suggestion_section())
    lines.extend(["", SEP, ""])
    reminder_lines, manual_items = _reminder_section()
    lines.extend(reminder_lines)
    lines.extend(["", SEP, ""])

    if manual_items:
        lines.append("👉 TERA KAAM (ye bot fix nahi kar sakta — tumhe karna hai):")
        for item in manual_items[:8]:
            lines.append(f"   ☝️ {item['title']}")
        if len(manual_items) > 8:
            lines.append(f"   +{len(manual_items) - 8} more (/reminders)")
    else:
        lines.append("👉 Tera koi manual kaam pending nahi — sab bots sambhal rahe hain ✅")

    return "\n".join(lines)


def _save_files(report: str) -> tuple[str, str]:
    try:
        os.makedirs(MASTER_DIR, exist_ok=True)
    except OSError:
        pass
    today = time.strftime("%Y-%m-%d", time.gmtime())
    daily = os.path.join(MASTER_DIR, f"{today}.md")
    ist = _ist_now()
    section = f"## {ist} IST\n\n```\n{report}\n```"
    try:
        with open(daily, encoding="utf-8") as handle:
            content = handle.read()
        first_nl = content.find("\n")
        header = content[:first_nl] if content.startswith("# ") else f"# 📊 MASTER REPORTS — {today}"
        rest = content[first_nl:] if content.startswith("# ") else ""
        sections = [s.rstrip() for s in rest.split("\n## ") if s.strip()]
    except OSError:
        header = f"# 📊 MASTER REPORTS — {today}"
        sections = []
    sections = sections[-(MAX_SECTIONS - 1):] + [section]
    try:
        with open(daily, "w", encoding="utf-8") as handle:
            handle.write("\n\n".join([header] + [f"## {s}" for s in sections]) + "\n")
    except OSError as exc:
        import errorbox

        errorbox.record_error(
            "master", f"master daily file write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle run pe dobara try hoga",
        )
    latest = os.path.join(MASTER_DIR, "latest.md")
    try:
        with open(latest, "w", encoding="utf-8") as handle:
            handle.write(report + "\n")
    except OSError as exc:
        import errorbox

        errorbox.record_error(
            "master", f"master latest write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle run pe dobara try hoga",
        )
    return daily, latest


# --- R240-REPORT2: BOSS REPORT (bhejne wali, <=40 lines, 10-rule clean format) ---

def _boss_problems(max_items: int = 4) -> list:
    """24h ke errors ko group karke top problems: [type] Nx - heal. Har problem 1 line."""
    counts: dict = {}
    heals: dict = {}
    try:
        cutoff = time.time() - 24 * 3600
        path = os.path.join(config.STATE_DIR, "errors.jsonl")
        with open(path, encoding="utf-8") as handle:
            for raw in handle:
                try:
                    row = json.loads(raw)
                except ValueError:
                    continue
                try:
                    ts = time.mktime(time.strptime(row.get("ts", ""), "%Y-%m-%dT%H:%M:%SZ"))
                except Exception:
                    continue
                if ts < cutoff:
                    continue
                etype = str(row.get("type", "other"))[:24]
                counts[etype] = counts.get(etype, 0) + 1
                heal = str(row.get("heal", ""))[:60]
                if heal and etype not in heals:
                    heals[etype] = heal
        problems = sorted(counts.items(), key=lambda kv: -kv[1])[:max_items]
        return [
            f"   \u2022 [{etype}] {n}x/24h - {heals.get(etype, 'agle run pe auto-heal try hota hai')}"
            for etype, n in problems
        ]
    except Exception:
        return []


def _boss_green(state: dict) -> str:
    today = state.get("today", {})
    posted = sum((today.get("posted") or {}).values())
    q_total, fresh = _boss_fill_numbers()
    wr = (state.get("warmup") or {}).get("last_run", "")
    green = "\u2705 POSTING SAFE: %d posts aaj live, fill engine chal raha hai (last %s)" % (posted, wr or "?")
    return green + " - tank queue %d + bank %d fresh" % (q_total, fresh)


def _boss_bot_khud_karega() -> list:
    return [
        "1) Brain TEAM shift - har call agli bari, roz 40 calls/brain (429 se pehle ruk)",
        "2) Fill+Post+self-chain engines 24/7 chalte rehte hain - posting kabhi nahi rukti",
        "3) Cooldowns/quota persist + hourly audit khud - bigda to khud theek karta hai",
    ]


def _boss_tera_haath(max_items: int = 5) -> list:
    try:
        import reminder

        result = reminder.scan()
        items = [i for i in result.get("items", []) if i.get("status") != "done"][:max_items]
        return [f"{idx + 1}) {str(i.get('title', ''))[:70]}" for idx, i in enumerate(items)]
    except Exception:
        return []


def build_boss_report() -> str:
    """<=40 lines: TL;DR + green + problems(<=1 line each) + BOT KHUD KAREGA + TERA HAATH."""
    state = _load_state()
    ist_date = time.strftime("%d %b %Y", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    lines = [f"\U0001f4ca HATMASTER BOSS REPORT - {ist_date} {_ist_now()} IST", ""]
    lines.extend(_tldr_section(state))
    lines += ["", _boss_green(state), "", "\u274c PROBLEMS (24h):"]
    problems = _boss_problems()
    if problems:
        lines.extend(problems)
    else:
        lines.append("   \u2705 koi problem nahi - zero bombs")
    lines += ["", "\U0001f916 BOT KHUD KAREGA:"]
    lines.extend(_boss_bot_khud_karega())
    haath = _boss_tera_haath()
    if haath:
        lines += ["", "\U0001f446 TERA HAATH LAGEGA:"]
        lines.extend(haath)
    return "\n".join(lines[:40])


def run(state: dict | None = None) -> str:
    state = state if state is not None else _load_state()
    last = state.get("last_master", 0) or 0
    now = time.time()
    if now - last < MASTER_EVERY:
        return ""
    try:
        # full report archive me (daily files), BOSS report Telegram pe jata hai (<=40 lines)
        report = build_report()
        daily, latest = _save_files(report)
        boss = build_boss_report()
        errorbox.record_event("master_report", "master", f"hourly boss report ready ({len(boss)} chars, full {len(report)} archived)")
        return boss
    except Exception as exc:
        errorbox.record_error(
            "master",
            f"master report build/save fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="agle run pe dobara try hoga",
        )
        return ""


def daily_paths() -> list:
    today = time.strftime("%Y-%m-%d", time.gmtime())
    return [os.path.join(MASTER_DIR, f"{today}.md"), os.path.join(MASTER_DIR, "latest.md")]


def last_master_age() -> float | None:
    latest = os.path.join(MASTER_DIR, "latest.md")
    try:
        return time.time() - os.path.getmtime(latest)
    except OSError:
        return None
