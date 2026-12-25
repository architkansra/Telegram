#!/usr/bin/env python3

import argparse
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

START = "<!-- RESUME:AUTO:START -->"
END = "<!-- RESUME:AUTO:END -->"
ROOT = Path(__file__).resolve().parent
_SECRET_ASSIGNMENT = re.compile(
    r"(?i)\b(api[_-]?key|token|secret|password|cookie|pat|authorization)\b(\s*[:=]\s*)([^\s,;]+)"
)
_PRIVATE_KEY = re.compile(
    r"-----BEGIN [^-]+PRIVATE KEY-----.*?-----END [^-]+PRIVATE KEY-----",
    re.S,
)
_CREDENTIAL_URL = re.compile(r"(?i)(https?://)[^\s/@]+:[^\s/@]+@")


def redact(value, limit=500):
    text = "" if value is None else str(value)
    text = _PRIVATE_KEY.sub("[REDACTED PRIVATE KEY]", text)
    text = _CREDENTIAL_URL.sub(r"\1[REDACTED]@", text)
    text = _SECRET_ASSIGNMENT.sub(
        lambda match: f"{match.group(1)}{match.group(2)}[REDACTED]", text
    )
    return text if limit is None else text[:limit]


def clean_value(value):
    if isinstance(value, dict):
        return {redact(key): clean_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean_value(item) for item in value]
    if isinstance(value, str):
        return redact(value)
    return value


def read_text(root, relative):
    try:
        return (root / relative).read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return ""


def read_json(root, relative):
    try:
        value = json.loads(read_text(root, relative))
        return value if isinstance(value, dict) else {}
    except (TypeError, ValueError):
        return {}


def command_output(root, args, timeout=15):
    env = dict(os.environ)
    env["GH_PROMPT_DISABLED"] = "1"
    try:
        result = subprocess.run(
            args,
            cwd=root,
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def git_info(root):
    status = command_output(root, ["git", "status", "--short"]).strip()
    recent = command_output(
        root, ["git", "log", "-5", "--pretty=format:%h %s"]
    )
    return {
        "branch": redact(command_output(root, ["git", "branch", "--show-current"]).strip() or "detached"),
        "head": redact(command_output(root, ["git", "rev-parse", "HEAD"]).strip()),
        "dirty": bool(status),
        "status": redact(status),
        "recent_commits": [redact(line) for line in recent.splitlines() if line.strip()],
    }


def state_info(root):
    state = read_json(root, "state/state.json")
    pending = []
    for item in state.get("pending") or []:
        if isinstance(item, dict):
            pending.append(
                {
                    key: clean_value(item.get(key))
                    for key in ("id", "job", "title", "requires_approval")
                }
            )
    return {
        "next_action": redact(state.get("next_action")),
        "last_run": clean_value(state.get("last_run") or {}),
        "retry_after": clean_value(state.get("retry_after") or {}),
        "pending_proposals": pending,
        "last_commit": redact(state.get("last_commit")),
        "heartbeat": state.get("heartbeat"),
        "update_offset": state.get("update_offset"),
    }


def manual_task_info(root):
    data = read_json(root, "state/pending_manual.json")
    items = [item for item in data.get("items") or [] if isinstance(item, dict)]
    open_items = [item for item in items if item.get("status", "open") == "open"]
    return {
        "total": len(items),
        "open": len(open_items),
        "items": [
            {
                key: clean_value(item.get(key))
                for key in ("id", "title", "category", "since", "status")
            }
            for item in open_items
        ],
    }


def posting_info(root):
    data = read_json(root, "state/posting_schedule.json")
    pending = data.get("pending_approval") or {}
    pending_summary = None
    if isinstance(pending, dict) and pending:
        pending_summary = {
            key: clean_value(pending.get(key))
            for key in ("id", "campaign_key", "campaign", "approved", "created_at", "card_sent")
        }
        clip = pending.get("clip") or {}
        if isinstance(clip, dict):
            pending_summary["clip"] = {
                key: clean_value(clip.get(key)) for key in ("video_id", "url", "status")
            }
    failed = []
    for key, value in (data.get("failed_campaigns") or {}).items():
        if isinstance(value, dict):
            failed.append(
                {
                    "key": redact(key),
                    "brand": clean_value(value.get("brand")),
                    "reason": clean_value(value.get("reason")),
                }
            )
    return {
        "pending_approval": pending_summary,
        "pending_yt": bool(data.get("pending_yt")),
        "pending_ig": bool(data.get("pending_ig")),
        "failed_campaigns": failed,
        "posted_today": [redact(key) for key in (data.get("posted_today") or {})],
        "last_post_at": redact(data.get("last_post_at")),
    }


def spec_kit_info(root):
    constitution = read_text(root, ".specify/memory/constitution.md")
    version_match = re.search(r"\*\*Version\*\*:\s*([^|\n]+)", constitution)
    features = []
    specs_root = root / "specs"
    if specs_root.is_dir():
        for tasks_path in sorted(specs_root.glob("*/tasks.md")):
            directory = tasks_path.parent
            try:
                tasks = tasks_path.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            features.append(
                {
                    "directory": redact(directory.relative_to(root).as_posix()),
                    "spec": (directory / "spec.md").is_file(),
                    "plan": (directory / "plan.md").is_file(),
                    "tasks_total": len(re.findall(r"- \[[ xX]\]", tasks)),
                    "tasks_done": len(re.findall(r"- \[[xX]\]", tasks)),
                }
            )
    pointer = read_json(root, ".specify/feature.json")
    return {
        "constitution_version": redact(version_match.group(1).strip()) if version_match else "",
        "feature_pointer": redact(pointer.get("feature_directory")),
        "features": features,
    }


def checkpoint_info(root):
    text = read_text(root, "CHECKPOINT.md")
    lines = text.splitlines()
    safety = []
    capturing = False
    for line in lines:
        if line.startswith("> **SAFETY OVERRIDE"):
            capturing = True
        if capturing:
            if line.startswith(">") or not line.strip():
                safety.append(line)
            else:
                break
    headings = [redact(line) for line in lines if line.startswith("## ")][:40]
    return {"safety_override": "\n".join(safety), "sections": headings}


def open_pr_info(root):
    output = command_output(
        root,
        [
            "gh",
            "pr",
            "list",
            "--state",
            "open",
            "--limit",
            "50",
            "--json",
            "number,title,isDraft,headRefName,url",
        ],
    )
    if not output:
        return {"available": False, "items": []}
    try:
        rows = json.loads(output)
    except (TypeError, ValueError):
        return {"available": False, "items": []}
    items = []
    for row in rows if isinstance(rows, list) else []:
        if isinstance(row, dict):
            items.append(
                {
                    "number": row.get("number"),
                    "title": redact(row.get("title")),
                    "isDraft": bool(row.get("isDraft")),
                    "headRefName": redact(row.get("headRefName")),
                    "url": redact(row.get("url")),
                }
            )
    return {"available": True, "items": items}


def collect(root=ROOT, include_prs=True):
    root = Path(root).resolve()
    git = git_info(root)
    state = state_info(root)
    open_prs = open_pr_info(root) if include_prs else {"available": False, "items": []}
    current_pr = next(
        (pr for pr in open_prs["items"] if pr.get("headRefName") == git["branch"]),
        None,
    )
    if current_pr:
        resume_next_action = (
            f"Continue draft PR #{current_pr['number']} ({current_pr['title']}); "
            "verify CI and wait for explicit merge approval."
        )
    elif git["dirty"]:
        resume_next_action = "Review uncommitted changes before continuing; preserve unrelated user work."
    else:
        resume_next_action = state["next_action"]
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "git": git,
        "rules": {
            "AGENTS.md": redact(read_text(root, "AGENTS.md"), limit=None),
            ".specify/memory/constitution.md": redact(
                read_text(root, ".specify/memory/constitution.md"), limit=None
            ),
        },
        "checkpoint": checkpoint_info(root),
        "state": state,
        "manual_tasks": manual_task_info(root),
        "posting": posting_info(root),
        "spec_kit": spec_kit_info(root),
        "open_prs": open_prs,
        "resume_next_action": redact(resume_next_action),
    }


def fenced(text, language="markdown"):
    longest = max((len(match.group(0)) for match in re.finditer(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{text}\n{fence}"


def render_markdown(data):
    git = data["git"]
    state = data["state"]
    lines = [
        "# Auto resume snapshot",
        "",
        f"Generated: {data['generated_at']}",
        "",
        "## Git",
        "",
        f"- Branch: `{git['branch']}`",
        f"- HEAD: `{git['head']}`",
        f"- Dirty: {git['dirty']}",
        f"- Status: {git['status'] or 'clean'}",
        "- Recent commits: " + ("; ".join(git["recent_commits"]) or "unavailable"),
        "",
        "## Rules to apply",
        "",
        "### AGENTS.md",
        "",
        fenced(data["rules"]["AGENTS.md"]),
        "",
        "### Spec Kit constitution",
        "",
        fenced(data["rules"][".specify/memory/constitution.md"]),
        "",
        "## Checkpoint safety and memory index",
        "",
        data["checkpoint"]["safety_override"] or "No safety override found",
        "",
        "Sections: " + ("; ".join(data["checkpoint"]["sections"]) or "unavailable"),
        "",
        "## Current state",
        "",
        f"- Resume next action: {data['resume_next_action']}",
        f"- Recorded next_action: {state['next_action']}",
        f"- Last run: {json.dumps(state['last_run'], ensure_ascii=False)}",
        f"- Retry after: {json.dumps(state['retry_after'], ensure_ascii=False)}",
        f"- Pending proposals: {json.dumps(state['pending_proposals'], ensure_ascii=False)}",
        "",
        "## Tasks and pending work",
        "",
        f"- Manual tasks: {json.dumps(data['manual_tasks'], ensure_ascii=False)}",
        f"- Posting: {json.dumps(data['posting'], ensure_ascii=False)}",
        f"- Spec Kit: {json.dumps(data['spec_kit'], ensure_ascii=False)}",
        f"- Open PRs: {json.dumps(data['open_prs'], ensure_ascii=False)}",
        "",
        "## Resume instructions",
        "",
        "1. Apply the rules above and verify the current branch/HEAD before editing.",
        "2. If this sandbox is on another branch, fetch/checkout the relevant branch first; never merge or push automatically.",
        "3. Continue from `next_action`, pending proposals, manual tasks, and Spec Kit tasks above.",
        "4. Owner approval and state validation remain mandatory; do not auto-approve or publish.",
        "5. At session end run `python3 resume.py --write`, review the diff, and commit only resume-related changes.",
        "",
    ]
    return "\n".join(lines)


def update_restore(path, markdown):
    path = Path(path)
    original = path.read_text(encoding="utf-8") if path.exists() else "# RESTORE\n"
    block = f"{START}\n{markdown}\n{END}"
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if pattern.search(original):
        updated = pattern.sub(lambda _: block, original, count=1)
    else:
        lines = original.splitlines(keepends=True)
        insert_at = 1 if lines else 0
        lines.insert(insert_at, "\n" + block + "\n")
        updated = "".join(lines)
    path.write_text(updated, encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan repository state for cross-sandbox resume")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args(argv)
    if args.write and args.json:
        parser.error("--write and --json cannot be used together")
    data = collect(args.root, include_prs=not args.offline)
    if args.write:
        update_restore(args.root / "RESTORE.md", render_markdown(data))
        print(f"updated {args.root / 'RESTORE.md'}")
    elif args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
