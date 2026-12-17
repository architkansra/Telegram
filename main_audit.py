SEP = "━━━━━━━━━━━━━━━━━━━━"


async def run_all(state: dict) -> dict:
    import executors

    results = {}
    status_lines = []

    try:
        import auditor

        result = auditor.audit()
        with open(result["path"], encoding="utf-8") as handle:
            await executors.commit_site_file(result["path"], handle.read())
        findings = len(result.get("findings", []))
        results["auditor"] = {"ok": True, "findings": findings}
        status_lines.append(f"✅ Auditor chala — findings: {findings}")
    except Exception as exc:
        logging_fail("auditor", exc)
        results["auditor"] = {"ok": False, "error": type(exc).__name__}
        status_lines.append(f"❌ Auditor FAIL — {type(exc).__name__} (bomb laga)")

    try:
        import audit_manager as audit_manager_mod

        result = audit_manager_mod.run_process_audit(state)
        if result.get("path"):
            with open(result["path"], encoding="utf-8") as handle:
                await executors.commit_site_file(result["path"], handle.read())
        results["audit_manager"] = {"ok": True}
        status_lines.append("✅ Process Audit Manager chala (research→draft→dupe steps)")
    except Exception as exc:
        logging_fail("audit_manager", exc)
        results["audit_manager"] = {"ok": False, "error": type(exc).__name__}
        status_lines.append(f"❌ Process Audit Manager FAIL — {type(exc).__name__} (bomb laga)")

    try:
        import account_watcher as account_watcher_mod

        result = await account_watcher_mod.run_account_watch(state)
        if result.get("path"):
            with open(result["path"], encoding="utf-8") as handle:
                await executors.commit_site_file(result["path"], handle.read())
        results["account_watcher"] = {"ok": True, "issues": result.get("issues", 0)}
        status_lines.append(f"✅ Account Error Watcher chala — issues: {result.get('issues', 0)}")
    except Exception as exc:
        logging_fail("account_watcher", exc)
        results["account_watcher"] = {"ok": False, "error": type(exc).__name__}
        status_lines.append(f"❌ Account Error Watcher FAIL — {type(exc).__name__} (bomb laga)")

    try:
        import live_manager as live_manager_mod

        result = await live_manager_mod.run_live_peek(state)
        if result.get("path"):
            with open(result["path"], encoding="utf-8") as handle:
                await executors.commit_site_file(result["path"], handle.read())
        results["live_manager"] = {"ok": True, "problems": result.get("problems", 0)}
        status_lines.append(
            f"✅ Live Peek Manager chala — peeked: {result.get('checked', 0)}, problems: {result.get('problems', 0)}"
        )
    except Exception as exc:
        logging_fail("live_manager", exc)
        results["live_manager"] = {"ok": False, "error": type(exc).__name__}
        status_lines.append(f"❌ Live Peek Manager FAIL — {type(exc).__name__} (bomb laga)")

    await _commit_umbrella_report(status_lines, results)
    return results


async def run_suggestions_standalone(state: dict) -> dict:
    import errorbox
    import executors

    try:
        import suggestion_manager as suggestion_manager_mod

        result = await suggestion_manager_mod.run_suggestions(state)
        if result.get("path"):
            with open(result["path"], encoding="utf-8") as handle:
                await executors.commit_site_file(result["path"], handle.read())
        if not result.get("conclusion"):
            errorbox.record_error(
                "suggestion_manager",
                "council down (sab brains empty) - is round suggestion nahi bana",
                heal="circuit breaker 5 min me auto-retry karega",
            )
            return {"ok": False}
        errorbox.record_event(
            "suggestion",
            "council",
            f"{result.get('topic', '')[:180]} (voices: {result.get('voices', 0)})",
        )
        return {"ok": True, "topic": result.get("topic", ""), "voices": result.get("voices", 0)}
    except Exception as exc:
        logging_fail("suggestion_manager", exc)
        return {"ok": False, "error": type(exc).__name__}


def logging_fail(name: str, exc: Exception) -> None:
    import logging

    import errorbox

    logging.exception(f"{name} fail")
    errorbox.record_error(name, f"run fail: {type(exc).__name__}: {str(exc)[:120]}")


async def _commit_umbrella_report(status_lines: list, results: dict) -> None:
    import config
    import errorbox
    import executors
    import os
    import time

    try:
        today = time.strftime("%Y-%m-%d", time.gmtime())
        out_dir = os.path.join(config.STATE_DIR, "main_audit")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, f"{today}.md")
        ok_count = sum(1 for r in results.values() if r.get("ok"))
        total = len(results)
        lines = [
            "# 🛡️ MAIN AUDIT — SAARE MANAGERS EK CHHAT KE NEECHE",
            "",
            f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST | "
            f"Managers theek: {ok_count}/{total} | Har kona bomb-wrapped",
            "",
            f"Managers: {total} is chhat ke neeche (auditor, process-audit, account-watcher, live-peek) — suggestion manager alag khada hai",
            f"Status: {ok_count}/{total} theek" + ("" if ok_count == total else " — fail wale pe bombs lage"),
            "",
            SEP,
            "",
            "## Is round ka hisaab",
            "",
        ]
        for line in status_lines:
            lines.append(f"- {line}")
        lines.append("")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
        with open(path, encoding="utf-8") as handle:
            await executors.commit_site_file(path, handle.read())
    except Exception as exc:
        errorbox.record_error("main_audit", f"umbrella report fail: {type(exc).__name__}: {str(exc)[:100]}")
