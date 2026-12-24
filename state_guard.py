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


_MANUAL_SYNC_REQUIRED = set()
_MISSING = object()


def _show(revision, path):
    result = _run(["git", "show", f"{revision}:{path}"])
    if result.returncode != 0:
        return None
    return result.stdout


def _merge_json_value(base, local, remote, path):
    if local == remote:
        return local
    if local == base:
        return remote
    if remote == base:
        return local
    if isinstance(local, dict) and isinstance(remote, dict):
        if base is not _MISSING and not isinstance(base, dict):
            raise ValueError(path)
        base_dict = base if isinstance(base, dict) else {}
        merged = {}
        for key in dict.fromkeys([*base_dict, *local, *remote]):
            value = _merge_json_value(
                base_dict.get(key, _MISSING),
                local.get(key, _MISSING),
                remote.get(key, _MISSING),
                f"{path}.{key}",
            )
            if value is not _MISSING:
                merged[key] = value
        return merged
    if isinstance(local, list) and isinstance(remote, list):
        if base is _MISSING:
            base = []
        if not isinstance(base, list):
            raise ValueError(path)
        if local[: len(base)] == base and remote[: len(base)] == base:
            result = list(local)
            for item in remote[len(base) :]:
                if item not in result:
                    result.append(item)
            return result
        raise ValueError(path)
    if path.endswith((".update_offset", ".heartbeat")) and isinstance(local, (int, float)) and isinstance(remote, (int, float)):
        return max(local, remote)
    raise ValueError(path)


def _jsonl_lines(text):
    if text is None:
        return []
    return [line for line in text.splitlines() if line.strip()]


def _merge_manifest_rows(base_rows, local_rows, remote_rows, path):
    mappings = []
    for rows in (base_rows, local_rows, remote_rows):
        mapping = {}
        for row in rows:
            if not isinstance(row, dict) or not row.get("campaign") or not row.get("video_id"):
                raise ValueError(path)
            key = (str(row["campaign"]), str(row["video_id"]))
            if key in mapping:
                raise ValueError(path)
            mapping[key] = row
        mappings.append(mapping)
    base_map, local_map, remote_map = mappings
    keys = list(dict.fromkeys([*base_map, *local_map, *remote_map]))
    output = []
    for key in keys:
        value = _merge_json_value(
            base_map.get(key, _MISSING),
            local_map.get(key, _MISSING),
            remote_map.get(key, _MISSING),
            f"{path}:{key[0]}:{key[1]}",
        )
        if value is not _MISSING:
            output.append(value)
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in output)


def _merge_jsonl_text(path, base_text, local_text, remote_text):
    if local_text == remote_text:
        return local_text
    if local_text == base_text:
        return remote_text or ""
    if remote_text == base_text:
        return local_text or ""
    if local_text is None or remote_text is None:
        raise ValueError(path)
    base_lines = _jsonl_lines(base_text)
    local_lines = _jsonl_lines(local_text)
    remote_lines = _jsonl_lines(remote_text)
    if path.endswith("manifest.jsonl"):
        try:
            base_rows = [json.loads(line) for line in base_lines]
            local_rows = [json.loads(line) for line in local_lines]
            remote_rows = [json.loads(line) for line in remote_lines]
        except (json.JSONDecodeError, TypeError) as exc:
            raise ValueError(f"{path}: invalid JSONL") from exc
        if all(
            isinstance(row, dict) and row.get("campaign") and row.get("video_id")
            for row in [*base_rows, *local_rows, *remote_rows]
        ):
            return _merge_manifest_rows(base_rows, local_rows, remote_rows, path)
    if local_lines[: len(base_lines)] == base_lines and remote_lines[: len(base_lines)] == base_lines:
        merged = list(local_lines)
        for line in remote_lines[len(base_lines) :]:
            if line not in merged:
                merged.append(line)
        return "".join(line + "\n" for line in merged)
    raise ValueError(path)


def _merge_conflicted_file(base_revision, local_revision, remote_revision, path):
    base_text = _show(base_revision, path)
    local_text = _show(local_revision, path)
    remote_text = _show(remote_revision, path)
    if local_text is None and remote_text is None:
        raise ValueError(path)
    if path.endswith(".json"):
        try:
            base = json.loads(base_text) if base_text is not None else _MISSING
            local = json.loads(local_text) if local_text is not None else _MISSING
            remote = json.loads(remote_text) if remote_text is not None else _MISSING
        except (json.JSONDecodeError, TypeError) as exc:
            raise ValueError(f"{path}: invalid JSON") from exc
        merged = _merge_json_value(base, local, remote, path)
        if merged is _MISSING:
            return None
        return json.dumps(merged, ensure_ascii=False, indent=2) + "\n"
    if path.endswith(".jsonl"):
        return _merge_jsonl_text(path, base_text, local_text, remote_text)
    raise ValueError(f"{path}: manual merge required")


def _write_conflict_resolution(path, content):
    if content is None:
        if os.path.exists(path):
            os.remove(path)
        return
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


def _commit_merge(branch, paths):
    errors = validate_tree(paths)
    if errors:
        _run(["git", "merge", "--abort"])
        _MANUAL_SYNC_REQUIRED.add(branch)
        print("state sync refused after merge: " + " | ".join(errors[:12]), file=sys.stderr)
        return False
    merge_head = _run(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"])
    if merge_head.returncode != 0 and not _cached_changes(()):
        return True
    committed = _run(["git", "commit", "--no-edit"])
    if committed.returncode != 0:
        _MANUAL_SYNC_REQUIRED.add(branch)
        print(_output(committed) or "git merge commit failed", file=sys.stderr)
        return False
    return True


def _merge_origin(branch, paths):
    remote = f"origin/{branch}"
    merged = _run(["git", "merge", "--no-commit", "--no-edit", remote])
    if merged.returncode == 0:
        return _commit_merge(branch, paths)
    unmerged = _run(["git", "diff", "--name-only", "--diff-filter=U"])
    if unmerged.returncode != 0:
        print(_output(unmerged) or "git diff failed", file=sys.stderr)
        return False
    conflicted = [line for line in unmerged.stdout.splitlines() if line]
    if not conflicted:
        print(_output(merged) or "git merge failed", file=sys.stderr)
        _run(["git", "merge", "--abort"])
        return False
    base_result = _run(["git", "merge-base", "HEAD", remote])
    if base_result.returncode != 0:
        print(_output(base_result) or "git merge-base failed", file=sys.stderr)
        _run(["git", "merge", "--abort"])
        return False
    base = base_result.stdout.strip()
    failures = []
    for path in conflicted:
        try:
            content = _merge_conflicted_file(base, "HEAD", remote, path)
            _write_conflict_resolution(path, content)
            added = _run(["git", "add", "--", path])
            if added.returncode != 0:
                raise RuntimeError(_output(added) or "git add failed")
        except Exception as exc:
            failures.append(f"{path}: {exc}")
    if failures:
        _run(["git", "merge", "--abort"])
        _MANUAL_SYNC_REQUIRED.add(branch)
        print("state sync skipped: merge conflict; manual resolution required: " + " | ".join(failures[:8]), file=sys.stderr)
        return False
    return _commit_merge(branch, paths)


def sync(branch, paths, message):
    paths = tuple(paths)
    if branch in _MANUAL_SYNC_REQUIRED:
        print("state sync skipped: previous merge conflict requires manual resolution; agli run retry", file=sys.stderr)
        return 1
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
        if not _merge_origin(branch, paths):
            return 1
        errors = validate_tree(paths)
        if errors:
            print("state sync refused after merge: " + " | ".join(errors[:12]), file=sys.stderr)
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
