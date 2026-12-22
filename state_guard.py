"""Validate state files and synchronize them without committing conflicts."""

import argparse
import glob
import json
import os
import re
import subprocess
import sys

CONFLICT = re.compile(rb"^(?:<<<<<<< |>>>>>>> |=======$)", re.M)


def _files(roots):
    for root in roots:
        for path in glob.glob(f"{root}/**", recursive=True):
            if not os.path.isfile(path):
                continue
            if ".corrupt" in os.path.basename(path):
                continue
            yield path


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def validate_tree(roots=("state", "bank")):
    errors = []
    for path in _files(roots):
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
        except OSError as exc:
            errors.append(f"{path}: {type(exc).__name__}")
            continue
        if CONFLICT.search(raw):
            errors.append(f"{path}: conflict markers")
        if not path.endswith((".json", ".jsonl")):
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeError as exc:
            errors.append(f"{path}: invalid UTF-8 ({exc})")
            continue
        if path.endswith(".json"):
            try:
                json.loads(text, object_pairs_hook=_unique_object)
            except (TypeError, ValueError) as exc:
                errors.append(f"{path}: invalid JSON ({exc})")
        else:
            for number, line in enumerate(text.splitlines(), 1):
                if not line.strip():
                    continue
                try:
                    json.loads(line, object_pairs_hook=_unique_object)
                except (TypeError, ValueError) as exc:
                    errors.append(f"{path}:{number}: invalid JSONL ({exc})")
                    break
    return errors


def _run(args):
    return subprocess.run(args, capture_output=True, text=True, timeout=120)


def _output(result):
    return (result.stdout + result.stderr).strip()


def _ensure_git_identity():
    for key, value in (("user.name", "earning-bot"), ("user.email", "action@github.com")):
        current = _run(["git", "config", "--get", key])
        if current.returncode == 0 and current.stdout.strip():
            continue
        if current.returncode not in (0, 1):
            raise RuntimeError(_output(current) or f"git config --get {key} failed")
        updated = _run(["git", "config", key, value])
        if updated.returncode != 0:
            raise RuntimeError(_output(updated) or f"git config {key} failed")


def _cached_changes(paths):
    result = _run(["git", "diff", "--cached", "--quiet", "--", *paths])
    if result.returncode not in (0, 1):
        raise RuntimeError(_output(result))
    return result.returncode == 1


def sync(branch, paths, message):
    paths = tuple(paths)
    errors = validate_tree(paths)
    if errors:
        print("state sync refused: " + " | ".join(errors[:12]), file=sys.stderr)
        return 1
    unmerged = _run(["git", "diff", "--name-only", "--diff-filter=U"])
    if unmerged.returncode != 0:
        print(_output(unmerged) or "git diff failed", file=sys.stderr)
        return 1
    if unmerged.stdout.strip():
        print("state sync refused: unmerged paths: " + unmerged.stdout.strip(), file=sys.stderr)
        return 1
    added = _run(["git", "add", "--", *paths])
    if added.returncode != 0:
        print(_output(added) or "git add failed", file=sys.stderr)
        return 1
    if not _cached_changes(paths):
        return 0
    try:
        _ensure_git_identity()
    except (RuntimeError, subprocess.SubprocessError) as exc:
        print(f"state sync refused: {exc}", file=sys.stderr)
        return 1
    committed = _run(["git", "commit", "-m", message, "--", *paths])
    if committed.returncode != 0:
        print(_output(committed) or "git commit failed", file=sys.stderr)
        return 1
    for _ in range(3):
        pushed = _run(["git", "push", "origin", f"HEAD:{branch}"])
        if pushed.returncode == 0:
            return 0
        output = _output(pushed)
        if not any(token in output for token in ("non-fast-forward", "fetch first", "rejected")):
            print(output or "git push failed", file=sys.stderr)
            return 1
        fetched = _run(["git", "fetch", "origin", branch])
        if fetched.returncode != 0:
            print(_output(fetched) or "git fetch failed", file=sys.stderr)
            return 1
        rebased = _run(["git", "rebase", f"origin/{branch}"])
        if rebased.returncode != 0:
            aborted = _run(["git", "rebase", "--abort"])
            if aborted.returncode != 0:
                print(_output(aborted) or "git rebase abort failed", file=sys.stderr)
                return 1
            print("state sync skipped: rebase conflict; push refused to protect state", file=sys.stderr)
            return 1
        errors = validate_tree(paths)
        if errors:
            print("state sync refused after rebase: " + " | ".join(errors[:12]), file=sys.stderr)
            return 1
    print("state sync failed after 3 push attempts", file=sys.stderr)
    return 1


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--branch", required=True)
    parser.add_argument("--message", required=True)
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args(argv)
    return sync(args.branch, args.paths, args.message)


if __name__ == "__main__":
    raise SystemExit(main())
