import json
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import state_guard


class StateGuardTest(unittest.TestCase):
    def test_sync_sets_missing_repo_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            home = os.path.join(tmp, "home")
            os.makedirs(repo)
            os.makedirs(home)

            def git(*args):
                return subprocess.run(
                    ["git", *args],
                    cwd=repo,
                    capture_output=True,
                    text=True,
                    check=True,
                )

            git("init", "-q")
            os.makedirs(os.path.join(repo, "state"))
            state_path = os.path.join(repo, "state", "test.json")
            with open(state_path, "w", encoding="utf-8") as handle:
                handle.write("{}\n")
            git("add", "state/test.json")
            git(
                "-c",
                "user.name=Base",
                "-c",
                "user.email=base@example.com",
                "commit",
                "-q",
                "-m",
                "base",
            )
            with open(state_path, "w", encoding="utf-8") as handle:
                handle.write('{"changed":true}\n')

            real_run = subprocess.run

            def run(args):
                if args[:2] == ["git", "push"]:
                    return subprocess.CompletedProcess(args, 0, stdout="", stderr="")
                return real_run(args, capture_output=True, text=True, timeout=120)

            previous_cwd = os.getcwd()
            try:
                os.chdir(repo)
                env = {
                    "HOME": home,
                    "PATH": os.environ.get("PATH", ""),
                    "GIT_CONFIG_NOSYSTEM": "1",
                }
                with (
                    patch.dict(os.environ, env, clear=True),
                    patch.object(state_guard, "_run", side_effect=run),
                ):
                    result = state_guard.sync("main", ("state/",), "test sync")
                identity = git("log", "-1", "--format=%an <%ae>").stdout.strip()
                name = git("config", "--get", "user.name").stdout.strip()
                email = git("config", "--get", "user.email").stdout.strip()
            finally:
                os.chdir(previous_cwd)

            self.assertEqual(result, 0)
            self.assertEqual(identity, "earning-bot <action@github.com>")
            self.assertEqual(name, "earning-bot")
            self.assertEqual(email, "action@github.com")

    def test_git_timeout_returns_retryable_result(self):
        with patch.object(
            state_guard.subprocess,
            "run",
            side_effect=subprocess.TimeoutExpired(["git", "push"], 120),
        ):
            result = state_guard._run(["git", "push"])
        self.assertEqual(result.returncode, 124)
        self.assertIn("timed out", result.stderr)

    def test_existing_identity_is_preserved(self):
        def run(args):
            if args[:3] == ["git", "config", "--get"]:
                return subprocess.CompletedProcess(args, 0, stdout="custom\n", stderr="")
            raise AssertionError(args)

        with patch.object(state_guard, "_run", side_effect=run):
            state_guard._ensure_git_identity()

    def test_json_merge_preserves_independent_changes_and_monotonic_offset(self):
        base = {"update_offset": 10, "heartbeat": 1, "last_run": {"a": 1}, "nested": {"x": 1}}
        local = {"update_offset": 20, "heartbeat": 2, "last_run": {"a": 1}, "nested": {"x": 1, "local": True}}
        remote = {"update_offset": 15, "heartbeat": 3, "last_run": {"a": 2}, "nested": {"x": 1, "remote": True}}
        merged = state_guard._merge_json_value(base, local, remote, "state/state.json")
        self.assertEqual(merged["update_offset"], 20)
        self.assertEqual(merged["heartbeat"], 3)
        self.assertEqual(merged["last_run"]["a"], 2)
        self.assertEqual(merged["nested"], {"x": 1, "local": True, "remote": True})

    def test_json_conflicting_scalar_fails_closed(self):
        with self.assertRaises(ValueError):
            state_guard._merge_json_value({"pointer": 1}, {"pointer": 2}, {"pointer": 3}, "state/test.json.pointer")

    def test_json_merge_preserves_concurrent_brain_counters_and_cooldowns(self):
        base = {
            "cursor": 1,
            "usage": {"router9": {"date": "2026-12-25", "calls": 10, "ok": 5, "fail": 5}},
        }
        local = {
            "cursor": 2,
            "usage": {"router9": {"date": "2026-12-25", "calls": 12, "ok": 6, "fail": 6}},
        }
        remote = {
            "cursor": 3,
            "usage": {"router9": {"date": "2026-12-25", "calls": 13, "ok": 5, "fail": 8}},
        }
        merged = state_guard._merge_json_value(base, local, remote, "state/brain_load.json")
        self.assertEqual(merged["cursor"], 3)
        self.assertEqual(merged["usage"]["router9"]["calls"], 15)
        self.assertEqual(merged["usage"]["router9"]["ok"], 6)
        self.assertEqual(merged["usage"]["router9"]["fail"], 9)
        cooldown = state_guard._merge_json_value(
            {"blockrun": 100}, {"blockrun": 200}, {"blockrun": 150}, "state/brain_cooldowns.json"
        )
        self.assertEqual(cooldown["blockrun"], 200)
        deleted_vs_updated = state_guard._merge_json_value(
            {"blockrun": 100}, {}, {"blockrun": 150}, "state/brain_cooldowns.json"
        )
        self.assertEqual(deleted_vs_updated["blockrun"], 150)
        dated = state_guard._merge_json_value(
            {"usage": {"router9": {"date": "2026-12-24"}}},
            {"usage": {"router9": {"date": "2026-12-25"}}},
            {"usage": {"router9": {"date": "2026-12-26"}}},
            "state/brain_load.json",
        )
        self.assertEqual(dated["usage"]["router9"]["date"], "2026-12-26")

    def test_json_merge_uses_latest_warmup_and_agent_timestamps(self):
        base = {"warmup": {"last_run": "2026-12-25 08:00"}, "last_run": {"article": 10}, "retry_after": {}}
        local = {"warmup": {"last_run": "2026-12-25 09:00"}, "last_run": {"article": 12}, "retry_after": {"social": 100}}
        remote = {"warmup": {"last_run": "2026-12-25 08:30"}, "last_run": {"article": 11}, "retry_after": {"social": 200}}
        merged = state_guard._merge_json_value(base, local, remote, "state/state.json")
        self.assertEqual(merged["warmup"]["last_run"], "2026-12-25 09:00")
        self.assertEqual(merged["last_run"]["article"], 12)
        self.assertEqual(merged["retry_after"]["social"], 200)

    def test_jsonl_append_merge_preserves_both_sides(self):
        merged = state_guard._merge_jsonl_text(
            "state/messages.jsonl",
            '{"n": 1}\n',
            '{"n": 1}\n{"n": 2}\n',
            '{"n": 1}\n{"n": 3}\n',
        )
        self.assertEqual([json.loads(line)["n"] for line in merged.splitlines()], [1, 2, 3])

    def test_jsonl_merge_preserves_rows_when_both_sides_trimmed_base(self):
        base = "".join(json.dumps({"n": n}) + "\n" for n in (1, 2, 3))
        local = "".join(json.dumps({"n": n}) + "\n" for n in (2, 3, 4))
        remote = "".join(json.dumps({"n": n}) + "\n" for n in (3, 5))
        merged = state_guard._merge_jsonl_text("state/messages.jsonl", base, local, remote)
        self.assertEqual([json.loads(line)["n"] for line in merged.splitlines()], [2, 3, 4, 5])

    def test_jsonl_arbitrary_row_deletion_still_fails_closed(self):
        base = '{"n": 1}\n{"n": 2}\n{"n": 3}\n'
        local = '{"n": 1}\n{"n": 3}\n{"n": 4}\n'
        remote = '{"n": 1}\n{"n": 2}\n{"n": 3}\n{"n": 5}\n'
        with self.assertRaises(ValueError):
            state_guard._merge_jsonl_text("state/messages.jsonl", base, local, remote)

    def test_manifest_merge_updates_existing_video_and_preserves_new_videos(self):
        base = [{"campaign": "Reach", "video_id": "v1", "status": "ready_to_post", "warnings": []}]
        local = [
            {"campaign": "Reach", "video_id": "v1", "status": "posted", "warnings": []},
            {"campaign": "Reach", "video_id": "v2", "status": "ready_to_post"},
        ]
        remote = [
            {"campaign": "Reach", "video_id": "v1", "status": "ready_to_post", "warnings": ["remote"]},
            {"campaign": "Reach", "video_id": "v3", "status": "ready_to_post"},
        ]
        merged = state_guard._merge_jsonl_text(
            "state/clip_pipeline/manifest.jsonl",
            "".join(json.dumps(row) + "\n" for row in base),
            "".join(json.dumps(row) + "\n" for row in local),
            "".join(json.dumps(row) + "\n" for row in remote),
        )
        rows = {row["video_id"]: row for row in map(json.loads, merged.splitlines())}
        self.assertEqual(rows["v1"]["status"], "posted")
        self.assertEqual(rows["v1"]["warnings"], ["remote"])
        self.assertEqual(set(rows), {"v1", "v2", "v3"})

    def test_sync_resolves_real_non_fast_forward_state_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            other = os.path.join(tmp, "other")
            remote = os.path.join(tmp, "remote.git")
            os.makedirs(repo)

            def git(*args, cwd=repo):
                return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True)

            git("init", "-q", "--bare", remote, cwd=tmp)
            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.com")
            os.makedirs(os.path.join(repo, "state"))
            with open(os.path.join(repo, "state", "test.json"), "w", encoding="utf-8") as handle:
                json.dump({"update_offset": 1, "nested": {"base": True}}, handle)
            with open(os.path.join(repo, "state", "log.jsonl"), "w", encoding="utf-8") as handle:
                handle.write('{"n": 1}\n')
            git("add", "state/")
            git("commit", "-q", "-m", "base")
            git("branch", "-M", "main")
            git("remote", "add", "origin", remote)
            git("push", "-q", "-u", "origin", "main")
            git("--git-dir", remote, "symbolic-ref", "HEAD", "refs/heads/main", cwd=tmp)
            git("-c", "protocol.file.allow=always", "clone", "-q", remote, other, cwd=tmp)
            git("config", "user.name", "Test", cwd=other)
            git("config", "user.email", "test@example.com", cwd=other)
            with open(os.path.join(other, "state", "test.json"), "w", encoding="utf-8") as handle:
                json.dump({"update_offset": 3, "nested": {"base": True, "remote": True}}, handle)
            with open(os.path.join(other, "state", "log.jsonl"), "a", encoding="utf-8") as handle:
                handle.write('{"n": 3}\n')
            git("add", "state/", cwd=other)
            git("commit", "-q", "-m", "remote change", cwd=other)
            git("push", "-q", "origin", "main", cwd=other)
            with open(os.path.join(repo, "state", "test.json"), "w", encoding="utf-8") as handle:
                json.dump({"update_offset": 5, "nested": {"base": True, "local": True}}, handle)
            with open(os.path.join(repo, "state", "log.jsonl"), "a", encoding="utf-8") as handle:
                handle.write('{"n": 2}\n')
            previous = os.getcwd()
            try:
                os.chdir(repo)
                state_guard._MANUAL_SYNC_REQUIRED.clear()
                result = state_guard.sync("main", ("state/",), "local sync")
            finally:
                os.chdir(previous)
                state_guard._MANUAL_SYNC_REQUIRED.clear()
            self.assertEqual(result, 0)
            merged = json.loads(git("--git-dir", remote, "show", "main:state/test.json", cwd=tmp).stdout)
            self.assertEqual(merged["update_offset"], 5)
            self.assertEqual(merged["nested"], {"base": True, "local": True, "remote": True})
            lines = git("--git-dir", remote, "show", "main:state/log.jsonl", cwd=tmp).stdout.splitlines()
            self.assertEqual([json.loads(line)["n"] for line in lines], [1, 2, 3])

    def test_json_merge_campaign_prefers_newer_window(self):
        base = {"campaign": {"topic": "old", "until": 0, "started_by": "old", "used_by": ["old"]}}
        local = {"campaign": {"topic": "local", "until": 100, "started_by": "local", "used_by": ["local"]}}
        remote = {"campaign": {"topic": "remote", "until": 200, "started_by": "remote", "used_by": ["remote"]}}
        merged = state_guard._merge_json_value(base, local, remote, "state/state.json")
        self.assertEqual(merged["campaign"]["topic"], "remote")
        self.assertEqual(merged["campaign"]["started_by"], "remote")
        self.assertEqual(merged["campaign"]["used_by"], ["remote"])

    def test_json_merge_campaign_combines_used_by_for_same_topic(self):
        base = {"campaign": {"topic": "same", "until": 0, "used_by": []}}
        local = {"campaign": {"topic": "same", "until": 100, "used_by": ["local"]}}
        remote = {"campaign": {"topic": "same", "until": 200, "used_by": ["remote"]}}
        merged = state_guard._merge_json_value(base, local, remote, "state/state.json")
        self.assertEqual(merged["campaign"]["used_by"], ["local", "remote"])

    def test_json_merge_campaign_same_window_merges_used_by(self):
        base = {"campaign": {"topic": "same", "until": 100, "started_by": "owner", "used_by": []}}
        local = {"campaign": {"topic": "same", "until": 100, "started_by": "owner", "used_by": ["local"]}}
        remote = {"campaign": {"topic": "same", "until": 100, "started_by": "owner", "used_by": ["remote"]}}
        merged = state_guard._merge_json_value(base, local, remote, "state/state.json")
        self.assertEqual(merged["campaign"]["used_by"], ["local", "remote"])

    def test_json_merge_campaign_equal_window_conflict_fails_closed(self):
        base = {"campaign": {"topic": "old", "until": 0}}
        local = {"campaign": {"topic": "local", "until": 100}}
        remote = {"campaign": {"topic": "remote", "until": 100}}
        with self.assertRaises(ValueError):
            state_guard._merge_json_value(base, local, remote, "state/state.json")


if __name__ == "__main__":
    unittest.main()
