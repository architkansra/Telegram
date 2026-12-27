"""Validate state files and synchronize them without committing conflicts."""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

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
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 124, stdout="", stderr="git command timed out")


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


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _timestamp_value(value):
    if _is_number(value):
        return float(value)
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
            try:
                parsed = datetime.strptime(text, fmt)
                break
            except ValueError:
                parsed = None
        if parsed is None:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.timestamp()


def _merge_timestamp(local, remote):
    local_value = _timestamp_value(local)
    remote_value = _timestamp_value(remote)
    if local_value is None or remote_value is None:
        return _MISSING
    return local if local_value >= remote_value else remote


def _campaign_until(campaign):
    value = campaign.get("until")
    return max(0.0, float(value)) if _is_number(value) else 0.0


def _merge_campaign(base, local, remote, path):
    if base is not _MISSING and not isinstance(base, dict):
        raise ValueError(path)
    local_until = _campaign_until(local)
    remote_until = _campaign_until(remote)
    same_topic = local.get("topic") == remote.get("topic")
    same_starter = local.get("started_by") == remote.get("started_by")
    if local_until == remote_until and not (same_topic and same_starter):
        raise ValueError(path)
    winner = local if local_until >= remote_until else remote
    if not str(winner.get("topic") or "").strip():
        raise ValueError(path)
    merged = dict(winner)
    if same_topic:
        merged["used_by"] = list(
            dict.fromkeys([*(local.get("used_by") or []), *(remote.get("used_by") or [])])
        )
    return merged


def _merge_json_value(base, local, remote, path):
    if local == remote:
        return local
    if local == base:
        return remote
    if remote == base:
        return local
    normalized_path = path.replace("\\", "/")
    if ".usage." in normalized_path and normalized_path.rsplit(".", 1)[-1] in {"calls", "ok", "fail"}:
        if _is_number(local) and _is_number(remote):
            if _is_number(base) and (local < base or remote < base):
                return max(local, remote)
            if _is_number(base):
                return local + remote - base
            return local + remote
    if normalized_path.startswith("state/brain_cooldowns.json."):
        values = [value for value in (local, remote) if value is not _MISSING]
        if values and all(_is_number(value) for value in values):
            return max(values)
    if ".retry_after." in normalized_path:
        values = [value for value in (local, remote) if value is not _MISSING]
        if values and all(_timestamp_value(value) is not None for value in values):
            if len(values) == 1:
                return values[0]
            merged = _merge_timestamp(local, remote)
            if merged is not _MISSING:
                return merged
    if (
        normalized_path.endswith(".last_run")
        or ".last_run." in normalized_path
        or (".usage." in normalized_path and normalized_path.endswith(".date"))
    ):
        merged = _merge_timestamp(local, remote)
        if merged is not _MISSING:
            return merged
    if path.endswith((".update_offset", ".heartbeat")) and _is_number(local) and _is_number(remote):
        return max(local, remote)
    if normalized_path.endswith(".cursor") and "brain_load.json" in normalized_path and _is_number(local) and _is_number(remote):
        return max(local, remote)
    if ".warmup." in normalized_path and normalized_path.rsplit(".", 1)[-1] in {"spent", "queue_posts", "bank_posts"}:
        if _is_number(local) and _is_number(remote):
            return max(local, remote)
    if normalized_path.endswith(".campaign") and isinstance(local, dict) and isinstance(remote, dict):
        return _merge_campaign(base, local, remote, path)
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
    if (
        "manifest.jsonl" in normalized_path
        and normalized_path.endswith(".status")
        and isinstance(local, str)
        and isinstance(remote, str)
    ):
        if {local, remote} == {"ready_to_post", "posted"}:
            return "posted"
        if {local, remote} == {"ready_to_post", "rejected"}:
            return "rejected"
    raise ValueError(path)


def _jsonl_lines(text):
    if text is None:
        return []
    return [line for line in text.splitlines() if line.strip()]


def _jsonl_rows(lines, path):
    rows = []
    for line in lines:
        try:
            rows.append(json.loads(line, object_pairs_hook=_unique_object))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{path}: invalid JSONL") from exc
    return rows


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


def _jsonl_row_key(row, key_name):
    if not isinstance(row, dict) or key_name not in row or row[key_name] in (None, ""):
        return None
    if key_name == "video_id":
        return (key_name, str(row.get("campaign") or ""), str(row[key_name]))
    return (key_name, str(row[key_name]))


def _keyed_jsonl_mappings(rows, key_name):
    mapping = {}
    for row in rows:
        key = _jsonl_row_key(row, key_name)
        if key is None or key in mapping:
            return None
        mapping[key] = row
    return mapping


def _merge_keyed_jsonl_rows(base_rows, local_rows, remote_rows, key_name, path):
    mappings = [_keyed_jsonl_mappings(rows, key_name) for rows in (base_rows, local_rows, remote_rows)]
    if any(mapping is None for mapping in mappings):
        return None
    base_map, local_map, remote_map = mappings
    keys = list(dict.fromkeys([*base_map, *local_map, *remote_map]))
    output = []
    for key in keys:
        value = _merge_json_value(
            base_map.get(key, _MISSING),
            local_map.get(key, _MISSING),
            remote_map.get(key, _MISSING),
            f"{path}:{key_name}:{key[-1]}",
        )
        if value is not _MISSING:
            output.append(value)
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in output)


def _event_key(row):
    return json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _prefix_trim_start(base_rows, side_rows):
    base_keys = [_event_key(row) for row in base_rows]
    side_keys = [_event_key(row) for row in side_rows]
    for start in range(len(base_keys)):
        suffix = base_keys[start:]
        if len(side_keys) >= len(suffix) and side_keys[: len(suffix)] == suffix:
            return start
    if not any(key in base_keys for key in side_keys):
        return len(base_keys)
    return None


def _merge_event_rows(base_rows, local_rows, remote_rows):
    mappings = []
    for rows in (base_rows, local_rows, remote_rows):
        mapping = {}
        for row in rows:
            mapping.setdefault(_event_key(row), row)
        mappings.append(mapping)
    base_map, local_map, remote_map = mappings
    keys = list(dict.fromkeys([*base_map, *local_map, *remote_map]))
    output = []
    for key in keys:
        if key in base_map and key not in local_map and key not in remote_map:
            continue
        row = local_map.get(key, remote_map.get(key, base_map.get(key)))
        output.append(row)
    return output


def _trim_event_rows(path, rows):
    if os.path.basename(path) not in {"messages.jsonl", "errors.jsonl"} or len(rows) <= 400:
        return rows

    def sort_key(item):
        index, row = item
        timestamp = _timestamp_value(row.get("ts")) if isinstance(row, dict) else None
        return (timestamp is not None, timestamp or 0, index)

    ordered = [row for _, row in sorted(enumerate(rows), key=sort_key)]
    return ordered[-400:]


def _merge_jsonl_text(path, base_text, local_text, remote_text):
    if local_text == remote_text:
        return local_text
    if local_text == base_text:
        return remote_text or ""
    if remote_text == base_text:
        return local_text or ""
    if local_text is None or remote_text is None:
        raise ValueError(path)
    base_rows = _jsonl_rows(_jsonl_lines(base_text), path)
    local_rows = _jsonl_rows(_jsonl_lines(local_text), path)
    remote_rows = _jsonl_rows(_jsonl_lines(remote_text), path)
    all_rows = [*base_rows, *local_rows, *remote_rows]
    if path.endswith("manifest.jsonl"):
        if not all(
            isinstance(row, dict) and row.get("campaign") and row.get("video_id")
            for row in all_rows
        ):
            raise ValueError(path)
        return _merge_manifest_rows(base_rows, local_rows, remote_rows, path)
    for key_name in ("id", "video_id", "url"):
        merged = _merge_keyed_jsonl_rows(base_rows, local_rows, remote_rows, key_name, path)
        if merged is not None:
            return merged
    if _prefix_trim_start(base_rows, local_rows) is None or _prefix_trim_start(base_rows, remote_rows) is None:
        raise ValueError(path)
    merged_rows = _trim_event_rows(path, _merge_event_rows(base_rows, local_rows, remote_rows))
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in merged_rows)


def _merge_conflicted_file(base_revision, local_revision, remote_revision, path):
    base_text = _show(base_revision, path)
    local_text = _show(local_revision, path)
    remote_text = _show(remote_revision, path)
    if local_text is None and remote_text is None:
        raise ValueError(path)
    if path.endswith(".json"):
        try:
            base = json.loads(base_text, object_pairs_hook=_unique_object) if base_text is not None else _MISSING
            local = json.loads(local_text, object_pairs_hook=_unique_object) if local_text is not None else _MISSING
            remote = json.loads(remote_text, object_pairs_hook=_unique_object) if remote_text is not None else _MISSING
        except (TypeError, ValueError) as exc:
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
        retryable = pushed.returncode == 124 or any(
            token in output for token in ("non-fast-forward", "fetch first", "rejected")
        )
        if not retryable:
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
