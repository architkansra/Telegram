import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ClippingDeliveryTest(unittest.TestCase):
    def test_one_shot_cli_skips_restart_loop(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")
        self.assertIn("if len(sys.argv) > 1:\n        main()\n    else:\n        while True:", source)

    def test_clip_files_are_committed_by_workflows(self):
        for name in ("bot.yml", "post.yml", "fill.yml"):
            text = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
            self.assertIn("drafts/clips/", text, name)

    def test_workflows_and_poster_use_current_branch(self):
        for name in ("bot.yml", "post.yml", "fill.yml"):
            text = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
            self.assertNotIn("--ref main", text, name)
        poster = (ROOT / "poster.py").read_text(encoding="utf-8")
        config = (ROOT / "config.py").read_text(encoding="utf-8")
        warmup = (ROOT / "warmup.py").read_text(encoding="utf-8")
        self.assertIn('os.getenv("GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3")', poster)
        self.assertIn('os.getenv("GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3")', config)
        self.assertIn('getattr(config, "GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3")', warmup)


    def test_post_workflow_guard_prevents_main_state_commits(self):
        text = (ROOT / ".github" / "workflows" / "post.yml").read_text(encoding="utf-8")
        self.assertIn("if: github.ref_name == 'vibe/telegram-earning-bot-3c4ce3'", text)
        self.assertIn("if: github.ref_name != 'vibe/telegram-earning-bot-3c4ce3'", text)
        self.assertIn("dispatch_default:", text)
        self.assertIn("DEFAULT_BRANCH: vibe/telegram-earning-bot-3c4ce3", text)
        self.assertIn('--ref "$DEFAULT_BRANCH"', text)


if __name__ == "__main__":
    unittest.main()
