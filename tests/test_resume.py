import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import resume


def credential_assignment(name, value):
    return name + "=" + value


class ResumeTest(unittest.TestCase):
    def make_root(self, root):
        root = Path(root)
        (root / "state").mkdir(parents=True)
        (root / ".specify" / "memory").mkdir(parents=True)
        (root / "specs" / "001-demo").mkdir(parents=True)
        (root / "AGENTS.md").write_text(
            "# Rules\nUse " + credential_assignment("token", "supersecret") + " only in tests.\n", encoding="utf-8"
        )
        (root / ".specify" / "memory" / "constitution.md").write_text(
            "# Constitution\n\n**Version**: 1.2.0\n", encoding="utf-8"
        )
        (root / "CHECKPOINT.md").write_text(
            "# CHECKPOINT\n\n> **SAFETY OVERRIDE — state sync:** fail closed.\n> Do not overwrite remote state.\n\n## Current section\nMemory\n\n## Older section\nOld\n",
            encoding="utf-8",
        )
        (root / "state" / "state.json").write_text(
            json.dumps(
                {
                    "next_action": "Continue current task",
                    "last_run": {"social": 123},
                    "retry_after": {},
                    "pending": [
                        {"id": "p1", "job": "social", "title": credential_assignment("password", "hunter2")}
                    ],
                }
            ),
            encoding="utf-8",
        )
        (root / "state" / "pending_manual.json").write_text(
            json.dumps(
                {
                    "items": [
                        {
                            "id": "m1",
                            "title": credential_assignment("api_key", "anothersecret"),
                            "category": "setup",
                            "status": "open",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        (root / "state" / "posting_schedule.json").write_text(
            json.dumps(
                {
                    "pending_approval": {
                        "id": "clip-1",
                        "campaign": "Reach",
                        "approved": False,
                        "clip": {"video_id": "v1"},
                    },
                    "failed_campaigns": {},
                    "posted_today": {},
                }
            ),
            encoding="utf-8",
        )
        (root / "specs" / "001-demo" / "spec.md").write_text("spec", encoding="utf-8")
        (root / "specs" / "001-demo" / "plan.md").write_text("plan", encoding="utf-8")
        (root / "specs" / "001-demo" / "tasks.md").write_text(
            "- [x] T001 done\n- [ ] T002 pending\n", encoding="utf-8"
        )
        (root / "RESTORE.md").write_text(
            "# RESTORE\n\nStatic ledger stays here.\n", encoding="utf-8"
        )
        return root

    def fake_command(self, root, args, timeout=15):
        if args[:2] == ["git", "branch"]:
            return "vibe/test\n"
        if args[:2] == ["git", "rev-parse"]:
            return "abc123\n"
        if args[:2] == ["git", "status"]:
            return ""
        if args[:2] == ["git", "log"]:
            return "abc123 test commit\n"
        return ""

    def test_collect_builds_actionable_snapshot_without_secrets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_root(tmp)
            with patch.object(resume, "command_output", side_effect=self.fake_command):
                data = resume.collect(root, include_prs=False)
            serialized = json.dumps(data)
            self.assertEqual(data["git"]["branch"], "vibe/test")
            self.assertEqual(data["state"]["next_action"], "Continue current task")
            self.assertEqual(data["spec_kit"]["constitution_version"], "1.2.0")
            self.assertEqual(data["spec_kit"]["features"][0]["tasks_total"], 2)
            self.assertEqual(data["posting"]["pending_approval"]["approved"], False)
            self.assertNotIn("supersecret", serialized)
            self.assertNotIn("hunter2", serialized)
            self.assertNotIn("anothersecret", serialized)
            self.assertIn("[REDACTED]", serialized)
            self.assertIn("fail closed", data["checkpoint"]["safety_override"])

    def test_update_restore_preserves_static_content_and_replaces_only_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "RESTORE.md"
            path.write_text("# RESTORE\n\nStatic ledger stays here.\n", encoding="utf-8")
            resume.update_restore(path, "first snapshot with literal \\n and \\d")
            first = path.read_text(encoding="utf-8")
            self.assertIn("Static ledger stays here.", first)
            self.assertIn("first snapshot with literal \\n and \\d", first)
            resume.update_restore(path, "second snapshot")
            second = path.read_text(encoding="utf-8")
            self.assertEqual(second.count(resume.START), 1)
            self.assertEqual(second.count(resume.END), 1)
            self.assertIn("Static ledger stays here.", second)
            self.assertIn("second snapshot", second)
            self.assertNotIn("first snapshot", second)

    def test_markdown_contains_resume_instructions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_root(tmp)
            with patch.object(resume, "command_output", side_effect=self.fake_command):
                data = resume.collect(root, include_prs=False)
            markdown = resume.render_markdown(data)
            self.assertIn("python3 resume.py --write", markdown)
            self.assertIn("Owner approval", markdown)
            self.assertIn("AGENTS.md", markdown)


if __name__ == "__main__":
    unittest.main()
